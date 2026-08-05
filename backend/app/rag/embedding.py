from sentence_transformers import SentenceTransformer

class EmbeddingModel:
    """Wrapper Around Sentence Transformer"""

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed(self, text: list[str]):
        embeddings = self.model.encode(text,convert_to_numpy = True, normalize_embeddings = True)
        return embeddings