import os
import logging
import bs4
import tiktoken
from time import sleep
from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader, PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

load_dotenv()
logger = logging.getLogger(__name__)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def _resolve_index_root() -> str:
    index_root = os.getenv("ALT_INDEX_ROOT", "./faiss_index")
    if os.path.isabs(index_root):
        return index_root
    return os.path.join(BASE_DIR, index_root)

def _clean_html(content: str) -> str:
    """Remove unnecessary HTML tags and scripts while preserving main content."""
    soup = bs4.BeautifulSoup(content, "html.parser")
    
    for element in soup(["script", "style", "nav", "footer", "iframe", "aside", "header", "meta", "link"]):
        element.decompose()
    
    return soup.get_text(separator="\n", strip=True)

def _count_tokens(text: str, model: str = "text-embedding-3-small") -> int:
    """Count tokens in text for a specific model."""
    try:
        encoding = tiktoken.encoding_for_model(model)
        return len(encoding.encode(text))
    except:
        return len(text) // 4

def _dedupe_documents(docs):
    """Remove near-identical documents to reduce index noise."""
    if not docs:
        return docs
    seen = set()
    unique = []
    for doc in docs:
        normalized = " ".join(doc.page_content.split()).lower()
        key = (doc.metadata.get("source"), normalized[:500])
        if key in seen:
            continue
        seen.add(key)
        unique.append(doc)
    removed = len(docs) - len(unique)
    if removed:
        logger.info(f"Removed {removed} duplicate documents")
    return unique

def _annotate_chunks(splits):
    for i, split in enumerate(splits):
        source = split.metadata.get("source", "unknown")
        split.metadata.setdefault("chunk_index", i)
        split.metadata.setdefault("chunk_id", f"{source}#chunk-{i}")
    return splits

def _validate_file_source(source: str) -> None:
    """Validate file source before processing."""
    if not os.path.exists(source):
        raise FileNotFoundError(f"File not found: {source}")
    
    file_ext = source.split('.')[-1].lower()
    if file_ext not in ['pdf', 'txt']:
        raise ValueError(f"Unsupported file format: {file_ext}. Use PDF or TXT")
    
    file_size = os.path.getsize(source)
    if file_size == 0:
        raise ValueError("File is empty")
    
    MAX_FILE_SIZE = 20 * 1024 * 1024
    if file_size > MAX_FILE_SIZE:
        raise ValueError(f"File too large ({file_size/1024/1024:.1f}MB). Max size: 20MB")

def _split_large_document(docs, max_tokens=250000):
    """Split documents into smaller parts if they exceed token limit."""
    if not docs:
        return docs

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    final_splits = []
    for doc in docs:
        doc_tokens = _count_tokens(doc.page_content)
        if doc_tokens <= max_tokens:
            final_splits.append(doc)
            continue

        logger.warning(f"Document too large ({doc_tokens} tokens). Splitting into smaller parts...")
        splits = text_splitter.split_documents([doc])

        for split in splits:
            split_tokens = _count_tokens(split.page_content)
            if split_tokens > max_tokens:
                sentences = split.page_content.split('. ')
                current_chunk = ""
                for sentence in sentences:
                    sentence_tokens = _count_tokens(sentence)
                    if _count_tokens(current_chunk) + sentence_tokens > max_tokens:
                        if current_chunk:
                            new_doc = type(split)(page_content=current_chunk, metadata=split.metadata.copy())
                            final_splits.append(new_doc)
                        current_chunk = sentence
                    else:
                        current_chunk += ". " + sentence if current_chunk else sentence
                if current_chunk:
                    new_doc = type(split)(page_content=current_chunk, metadata=split.metadata.copy())
                    final_splits.append(new_doc)
            else:
                final_splits.append(split)

    logger.info(f"Split large documents into {len(final_splits)} parts")
    return final_splits

def _init_embeddings(api_key: str, retries: int = 3):
    """Initialize embeddings with small retry for transient errors."""
    from time import sleep

    last_err = None
    for attempt in range(1, retries + 1):
        try:
            return OpenAIEmbeddings(
                model="text-embedding-3-small",
                api_key=api_key,
                base_url=os.getenv("OPENAI_BASE_URL"),
                chunk_size=100
            )
        except Exception as e:
            last_err = e
            logger.warning(f"Embeddings init attempt {attempt} failed: {e}")
            sleep(2 * attempt)

    raise RuntimeError(f"Failed to initialize embeddings: {last_err}")

def _build_vector_store(splits, embeddings, index_dir: str) -> int:
    """Create and persist a FAISS vector store."""
    if not splits:
        raise ValueError("No chunks were created after splitting")

    logger.info("📊 Creating FAISS vector store...")

    if len(splits) > 1000:
        logger.info(f"Processing {len(splits)} chunks in batches...")
        batch_size = 500
        vector_store = None

        for i in range(0, len(splits), batch_size):
            batch = splits[i:i + batch_size]
            logger.info(f"Processing batch {i//batch_size + 1}/{(len(splits)-1)//batch_size + 1}")

            if vector_store is None:
                vector_store = FAISS.from_documents(batch, embeddings)
            else:
                vector_store.add_documents(batch)
    else:
        vector_store = FAISS.from_documents(splits, embeddings)

    os.makedirs(index_dir, exist_ok=True)

    logger.info("💾 Saving vector store...")
    vector_store.save_local(index_dir)

    logger.info(f"✅ Created vector store with {len(splits)} chunks")
    return len(splits)

def _load_url_documents(sources):
    """Load documents from URLs with basic HTML cleanup."""
    docs = []
    for source in sources:
        url = source["url"]
        logger.info(f"📥 Loading URL: {url}")
        try:
            loader = WebBaseLoader(
                web_paths=(url,),
                requests_kwargs={
                    "headers": {
                        "User-Agent": (
                            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                            "AppleWebKit/537.36 (KHTML, like Gecko) "
                            "Chrome/91.0.4472.124 Safari/537.36"
                        )
                    }
                }
            )
            loaded = loader.load()
            for doc in loaded:
                doc.page_content = _clean_html(doc.page_content)
                doc.metadata.update({
                    "source": url,
                    "lang": source.get("lang"),
                    "category": source.get("category")
                })
            docs.extend(loaded)
        except Exception as exc:
            logger.warning(f"Failed to load {url}: {exc}")
    return docs

def reindex_sources(sources, index_dir: str) -> int:
    """Reindex content from a list of sources with metadata."""
    try:
        docs = _load_url_documents(sources)

        if not docs:
            raise ValueError("No documents were loaded")

        docs = _dedupe_documents(docs)
        docs = _split_large_document(docs, max_tokens=250000)

        total_tokens = sum(_count_tokens(doc.page_content) for doc in docs)
        logger.info(f"📄 Loaded {len(docs)} documents with {total_tokens} total tokens")

        logger.info("✂️ Splitting document into chunks...")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=150,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        splits = text_splitter.split_documents(docs)
        splits = _annotate_chunks(splits)

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY not found in environment variables")

        embeddings = _init_embeddings(api_key)
        return _build_vector_store(splits, embeddings, index_dir=index_dir)

    except Exception as e:
        logger.error(f"Indexing failed: {str(e)}")
        raise RuntimeError(f"Indexing failed: {str(e)}")

def reindex_video_transcript(video_title: str, transcript: str, video_info: str = "") -> int:
    """Index video transcript content."""
    try:
        if not transcript or not transcript.strip():
            raise ValueError("No transcript content provided")
        
        logger.info(f"📥 Indexing video transcript: {video_title}")
        
        # Create a document from the transcript
        metadata = {
            "source": f"YouTube Video: {video_title}",
            "type": "video_transcript",
            "video_info": video_info
        }
        
        doc = Document(page_content=transcript, metadata=metadata)
        docs = [doc]
        
        # Split the transcript into chunks
        logger.info("✂️ Splitting transcript into chunks...")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=150,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        splits = text_splitter.split_documents(docs)
        splits = _annotate_chunks(splits)
        
        if not splits:
            raise ValueError("No chunks were created after splitting")
        
        logger.info(f"Created {len(splits)} chunks from transcript")
        
        # Create embeddings and vector store
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY not found in environment variables")
        
        embeddings = _init_embeddings(api_key)
        
        logger.info("📊 Creating FAISS vector store...")
        
        if len(splits) > 1000:
            logger.info(f"Processing {len(splits)} chunks in batches...")
            batch_size = 500
            vector_store = None
            
            for i in range(0, len(splits), batch_size):
                batch = splits[i:i + batch_size]
                logger.info(f"Processing batch {i//batch_size + 1}/{(len(splits)-1)//batch_size + 1}")
                
                # Retry per batch to handle transient timeouts
                last_err = None
                for attempt in range(1, 4):
                    try:
                        if vector_store is None:
                            vector_store = FAISS.from_documents(batch, embeddings)
                        else:
                            vector_store.add_documents(batch)
                        break
                    except Exception as e:
                        last_err = e
                        logger.warning(f"Batch {i//batch_size + 1} attempt {attempt} failed: {e}")
                        sleep(2 * attempt)
                else:
                    raise RuntimeError(f"Failed processing batch {i//batch_size + 1}: {last_err}")
        else:
            vector_store = FAISS.from_documents(splits, embeddings)
        
        index_dir = _resolve_index_root()
        os.makedirs(index_dir, exist_ok=True)

        logger.info("💾 Saving vector store...")
        vector_store.save_local(index_dir)

        logger.info(f"✅ Created vector store with {len(splits)} chunks from video transcript")
        return len(splits)
        
    except Exception as e:
        logger.error(f"Video transcript indexing failed: {str(e)}")
        raise RuntimeError(f"Video transcript indexing failed: {str(e)}")

def reindex(source: str) -> int:
    """Reindex content from URL or file."""
    try:
        if source.startswith(('http://', 'https://')):
            docs = _load_url_documents([{"url": source}])
        else:
            _validate_file_source(source)
            file_ext = source.split('.')[-1].lower()
            
            if file_ext == 'pdf':
                logger.info(f"📥 Loading PDF file: {source}")
                loader = PyPDFLoader(source)
                docs = loader.load()
            
            elif file_ext == 'txt':
                logger.info(f"📥 Loading TXT file: {source}")
                loader = TextLoader(source, encoding='utf-8', autodetect_encoding=True)
                docs = loader.load()
            
            for doc in docs:
                doc.metadata.setdefault("source", source)
        
        if not docs:
            raise ValueError("No documents were loaded")
            
        if not docs[0].page_content.strip():
            raise ValueError("No content found in the document")
        
        docs = _dedupe_documents(docs)
        docs = _split_large_document(docs, max_tokens=250000)
        
        total_tokens = sum(_count_tokens(doc.page_content) for doc in docs)
        logger.info(f"📄 Loaded document with {total_tokens} total tokens")
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY not found in environment variables")

        logger.info("✂️ Splitting document into chunks...")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=150,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        splits = text_splitter.split_documents(docs)
        splits = _annotate_chunks(splits)
        logger.info(f"Created {len(splits)} chunks")

        embeddings = _init_embeddings(api_key)
        index_dir = _resolve_index_root()
        return _build_vector_store(splits, embeddings, index_dir=index_dir)
        
    except Exception as e:
        logger.error(f"Indexing failed: {str(e)}")
        raise RuntimeError(f"Indexing failed: {str(e)}")

def get_index_info(index_dir: str = "./faiss_index") -> dict:
    """Get information about the current index."""
    if not os.path.isabs(index_dir):
        index_dir = os.path.join(BASE_DIR, index_dir)
    if not os.path.exists(index_dir):
        return None
    
    try:
        index_files = [f for f in os.listdir(index_dir) if f.endswith('.faiss') or f.endswith('.pkl')]
        if not index_files:
            return None
            
        total_size = sum(os.path.getsize(os.path.join(index_dir, f)) for f in os.listdir(index_dir))
        
        return {
            "exists": True,
            "file_count": len(index_files),
            "total_size": total_size,
            "path": os.path.abspath(index_dir)
        }
        
    except Exception as e:
        logger.error(f"Error getting index info: {str(e)}")
        return None

def clear_index(index_dir: str = "./faiss_index") -> bool:
    """Clear the FAISS index."""
    try:
        if not os.path.isabs(index_dir):
            index_dir = os.path.join(BASE_DIR, index_dir)
        if os.path.exists(index_dir):
            for file in os.listdir(index_dir):
                file_path = os.path.join(index_dir, file)
                if os.path.isfile(file_path):
                    os.remove(file_path)
            logger.info("✅ Index cleared successfully")
            return True
        return False
    except Exception as e:
        logger.error(f"Error clearing index: {str(e)}")
        return False
