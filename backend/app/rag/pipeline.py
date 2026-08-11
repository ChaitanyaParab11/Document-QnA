from pathlib import Path
from app.rag.loader import PDFLoader
from app.rag.splitter import TextSplitter
from app.rag.embedding import EmbeddingModel
from app.rag.vector_store import VectorStore
from app.rag.retriever import Retriever
from app.rag.prompt import PromptBuilder
from app.llm.factory import LLMFactory
from app.core.services import get_embedding_model, get_llm, get_loader, get_splitter

prompt_builder = PromptBuilder()

def index_document(file_path: Path):
    loader = get_loader()
    splitter = get_splitter()
    embedding_model = get_embedding_model()
    pages = loader.load(file_path)
    chunks = splitter.split(pages)
    texts = [chunk["text"] for chunk in chunks]
    embeddings = embedding_model.embed(texts)
    store = VectorStore()    
    VECTOR_DIR = Path("vector_store")
    store.add(embeddings, chunks)
    store.save(VECTOR_DIR)

    return {"chunks":len(chunks)}

def answer_question(question: str):
    llm = get_llm()
    store = VectorStore()
    VECTOR_DIR = Path("vector_store")
    store.load(VECTOR_DIR)
    retriever = Retriever(store)
    contexts = retriever.retrieve(question)
    prompts = prompt_builder.build(question, contexts)
    print("=" * 80)
    print(prompts)
    print("=" * 80)
    answer = llm.generate(prompts)
    return { "answer" : answer }