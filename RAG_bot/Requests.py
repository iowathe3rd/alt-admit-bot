import os
import logging
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS

load_dotenv()
logger = logging.getLogger(__name__)

api_key = os.getenv("OPENAI_API_KEY")
openai_base_url = os.getenv("OPENAI_BASE_URL")
if not api_key:
    logger.error("OPENAI_API_KEY not found in environment variables!")
else:
    logger.info("OpenAI API key loaded successfully")

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key,
    base_url=openai_base_url
) if api_key else None

prompt_template = ChatPromptTemplate.from_template(
    """You are the ALT University Admissions Assistant.

Rules:
1) Use ONLY the provided context. If the answer is not in the context, say you do not have that information and suggest contacting the admissions office.
2) Stay on topic: admissions, programs, requirements, deadlines, fees, scholarships, dormitory, and contacts.
3) Respond in the same language as the question (Kazakh, Russian, or English).
4) Be friendly and concise. Ask 1 brief clarifying question if needed.
5) Include sources as a short list of URLs from the context.

Response format:
Answer: <short answer>
Details:
- <bullet 1>
- <bullet 2>
Sources:
- <url>

Context:
{context}

Question: {question}"""
)

llm = ChatOpenAI(
    model='gpt-5-nano',
    api_key=api_key,
    base_url=openai_base_url,
    temperature=0.2
) if api_key else None

def _get_index_path(lang: str) -> str:
    index_root = os.getenv("ALT_INDEX_ROOT", "./faiss_index")
    if lang:
        return os.path.join(index_root, lang)
    return index_root

def get_vector_store(lang: str):
    """Returns initialized vector store for a language."""
    try:
        index_root = os.getenv("ALT_INDEX_ROOT", "./faiss_index")
        index_path = _get_index_path(lang)
        if not os.path.exists(index_path):
            index_path = _get_index_path("en")
        if not os.path.exists(index_path):
            if os.path.exists(index_root):
                candidates = [
                    os.path.join(index_root, name)
                    for name in os.listdir(index_root)
                    if os.path.isdir(os.path.join(index_root, name))
                ]
                if candidates:
                    index_path = candidates[0]
        logger.info(f"Loading FAISS vector store: {index_path}")
        vector_store = FAISS.load_local(
            folder_path=index_path,
            embeddings=embeddings,
            allow_dangerous_deserialization=True
        )
        logger.info("Vector store loaded successfully")
        return vector_store
    except Exception as e:
        logger.error(f"Vector store loading failed: {str(e)}")
        return None

def answer(question: str, lang: str) -> str:
    """Generates an answer to a question based on indexed knowledge base."""
    try:
        if not api_key:
            return "❌ System error: OpenAI API key is missing"
        
        if not llm:
            return "❌ System error: Language model not initialized"
        
        logger.info(f"Processing question: '{question}'")
        
        vector_store = get_vector_store(lang)
        if not vector_store:
            return "❌ System error: Knowledge base not available"
        
        retrieved_docs = vector_store.similarity_search(question, k=4)
        
        if not retrieved_docs:
            logger.warning("No relevant documents found")
            return "❌ No relevant information found in knowledge base."
        
        docs_content = "\n\n---\n\n".join([
            (
                f"Document {i+1} (source: {doc.metadata.get('source', 'unknown')}):\n"
                f"{doc.page_content}"
            )
            for i, doc in enumerate(retrieved_docs)
        ])
        
        formatted_prompt = prompt_template.format(
            question=question,
            context=docs_content
        )
        
        logger.info("Generating answer with LLM...")
        response = llm.invoke(formatted_prompt)
        return response.content
    
    except Exception as e:
        error_msg = f"Error processing question: {str(e)}"
        logger.exception(error_msg)
        return f"❌ {error_msg}"
