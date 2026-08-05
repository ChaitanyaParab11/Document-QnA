from pathlib import Path
import pickle

import faiss
import numpy as np

class VectorStore:
    def __init__(self):
        self.index = None
        self.metadata = []

    def add(self, embeddings: np.ndarray, metadata: list[dict]):
        if self.index is None:
            dimension = embeddings.shape[1]
            self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)
        self.metadata.extend(metadata)

    def save(self, folder: Path):
        folder.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(folder/"index.faiss"))
        with open(folder/"metadata.pkl", "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self, folder: Path):
        self.index = faiss.read_index(str(folder/"index.faiss"))
        with open(folder/"metadata.pkl", "rb") as f:
            self.metadata = pickle.load(f)

    def search(self, query_embedding, k: int=5):
        if self.index is None:
            raise RuntimeError("Vector store is not loaded")
        scores, indices = self.index.search(query_embedding, k)
        results = []
        for score,idx in zip(scores[0],indices[0]):
            if idx == -1:
                continue
            results.append({"score":float(score),"metadata":self.metadata[idx]})
        return results