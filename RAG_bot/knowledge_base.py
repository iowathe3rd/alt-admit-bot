import json
import logging
import os

from indexer import reindex_sources

logger = logging.getLogger(__name__)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def _resolve_path(path: str, default_path: str) -> str:
    if not path:
        return default_path
    if os.path.isabs(path):
        return path
    return os.path.join(BASE_DIR, path)

DEFAULT_SOURCES_PATH = _resolve_path(
    os.getenv("ALT_SOURCES_PATH"),
    os.path.join(BASE_DIR, "data", "alt_sources.json")
)
DEFAULT_INDEX_ROOT = _resolve_path(
    os.getenv("ALT_INDEX_ROOT"),
    os.path.join(BASE_DIR, "faiss_index")
)

def _load_sources(path: str):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Sources file not found: {path}")
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)

def _group_sources_by_lang(sources):
    grouped = {}
    for source in sources:
        lang = source.get("lang", "unknown")
        grouped.setdefault(lang, []).append(source)
    return grouped

def ensure_knowledge_base(sources_path: str = DEFAULT_SOURCES_PATH, index_root: str = DEFAULT_INDEX_ROOT):
    """Build missing FAISS indexes for each language."""
    sources = _load_sources(sources_path)
    grouped = _group_sources_by_lang(sources)

    for lang, lang_sources in grouped.items():
        index_dir = os.path.join(index_root, lang)
        if os.path.exists(index_dir) and os.listdir(index_dir):
            logger.info(f"FAISS index already exists for {lang}: {index_dir}")
            continue

        logger.info(f"Building FAISS index for {lang} from {len(lang_sources)} sources...")
        reindex_sources(lang_sources, index_dir=index_dir)

def rebuild_knowledge_base(sources_path: str = DEFAULT_SOURCES_PATH, index_root: str = DEFAULT_INDEX_ROOT):
    """Rebuild all indexes from scratch."""
    sources = _load_sources(sources_path)
    grouped = _group_sources_by_lang(sources)

    for lang, lang_sources in grouped.items():
        index_dir = os.path.join(index_root, lang)
        if os.path.exists(index_dir):
            for filename in os.listdir(index_dir):
                file_path = os.path.join(index_dir, filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)

        logger.info(f"Rebuilding FAISS index for {lang} from {len(lang_sources)} sources...")
        reindex_sources(lang_sources, index_dir=index_dir)
