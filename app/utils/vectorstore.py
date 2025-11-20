import os
import numpy as np
import faiss
import pickle
from typing import List, Dict, Any
from app.config import settings

INDEX_PATH = settings.VECTOR_STORE_PATH + ".index"
META_PATH = settings.VECTOR_STORE_PATH + ".meta.pkl"

class FaissVectorStore:
    def __init__(self, dim: int):
        self.dim = dim
        self.index = None
        self.metadata = []
        self._load_or_init()

    def _load_or_init(self):
        if os.path.exists(INDEX_PATH) and os.path.exists(META_PATH):
            self.index = faiss.read_index(INDEX_PATH)
            with open(META_PATH, "rb") as f:
                self.metadata = pickle.load(f)
        else:
            self.index = faiss.IndexFlatL2(self.dim)
            self.metadata = []

    def add(self, vectors: np.ndarray, metadatas: List[Dict[str, Any]]):
        assert vectors.shape[1] == self.dim
        start_id = len(self.metadata)
        self.index.add(vectors)
        for i, meta in enumerate(metadatas):
            meta['_id'] = start_id + i
        self.metadata.extend(metadatas)
        self._persist()

    def query(self, vector: np.ndarray, top_k: int = 5):
        if self.index.ntotal == 0:
            return []
        distances, idxs = self.index.search(vector.reshape(1, -1), top_k)
        results = []
        for dist, idx in zip(distances[0], idxs[0]):
            if idx < 0 or idx >= len(self.metadata):
                continue
            m = self.metadata[idx]
            results.append({"score": float(dist), "meta": m})
        return results

    def _persist(self):
        faiss.write_index(self.index, INDEX_PATH)
        with open(META_PATH, "wb") as f:
            pickle.dump(self.metadata, f)
