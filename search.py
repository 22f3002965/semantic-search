import faiss
import numpy as np
from embeddings import get_embeddings

class SemanticSearch:
    def __init__(self, documents):
        self.documents = documents

        # Generate embeddings and convert to float32 (REQUIRED for FAISS)
        self.embeddings = np.array(
            get_embeddings([doc["content"] for doc in documents])
        ).astype("float32")

        # Normalize for cosine similarity
        faiss.normalize_L2(self.embeddings)

        # Create FAISS index
        dim = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dim)
        self.index.add(self.embeddings)

        print("Embeddings indexed successfully.")

    def search(self, query, k=12):
        # Generate query embedding and convert to float32
        q_emb = np.array(
            get_embeddings([query])
        ).astype("float32")

        # Normalize query embedding
        faiss.normalize_L2(q_emb)

        # Search top k
        scores, indices = self.index.search(q_emb, k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            results.append({
                "id": self.documents[idx]["id"],
                "score": float(score),  # Already cosine similarity (0–1)
                "content": self.documents[idx]["content"],
                "metadata": self.documents[idx].get("metadata", {})
            })

        return results
