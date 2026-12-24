import json
import numpy as np


class VectorStore:
    """A tiny vector database: chunks, their vectors, and a search."""

    def __init__(self, chunks=None, vectors=None):
        self.chunks = chunks or []
        self.vectors = vectors  # 2D array: one row per chunk

    def add(self, chunks, vectors):
        self.chunks += chunks
        if self.vectors is None:
            self.vectors = vectors
        else:
            self.vectors = np.vstack([self.vectors, vectors])

    def search(self, query_vector, k=4):
        """Return the k chunks most similar to the query, best first."""
        scores = self.vectors @ query_vector  # one score per chunk
        best = np.argsort(scores)[::-1][:k]  # positions of the top k
        results = []
        for i in best:
            score = round(float(scores[i]), 3)
            results.append({**self.chunks[i], "score": score})
        return results

    def save(self, folder):
        np.save(f"{folder}/vectors.npy", self.vectors)
        with open(f"{folder}/chunks.json", "w") as f:
            json.dump(self.chunks, f)

    @classmethod
    def load(cls, folder):
        with open(f"{folder}/chunks.json") as f:
            chunks = json.load(f)
        return cls(chunks, np.load(f"{folder}/vectors.npy"))
