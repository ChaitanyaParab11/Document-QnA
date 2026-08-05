from app.core.services import get_embedding_model
from app.rag.vector_store import VectorStore

class Retriever: 
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store
        self.embedding_model = get_embedding_model()

    def retrieve(self, query: str, k: int = 5):
        query_embedding = self.embedding_model.embed([query])
        results = self.vector_store.search(query_embedding = query_embedding, k=k)
        return results