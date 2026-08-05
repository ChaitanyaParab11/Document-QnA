from functools import lru_cache

from app.llm.factory import LLMFactory
from app.rag.embedding import EmbeddingModel
from app.rag.loader import PDFLoader
from app.rag.splitter import TextSplitter

@lru_cache(maxsize=1)
def get_loader() -> PDFLoader:
    return PDFLoader()

@lru_cache(maxsize=1)
def get_splitter() -> TextSplitter:
    return TextSplitter()

@lru_cache(maxsize=1)
def get_embedding_model() -> EmbeddingModel:
    return EmbeddingModel()  

@lru_cache(maxsize=1)
def get_llm():
    return LLMFactory.create()
