import numpy as np
import faiss
import pickle
from typing import List, Tuple
from sentence_transformers import SentenceTransformer
from app.core.config import EMBEDDING_MODEL, FAISS_INDEX_PATH, CHUNKS_PATH, TOP_K_RESULTS

class EmbeddingService:
    def __init__(self):
        self.embedder = SentenceTransformer(EMBEDDING_MODEL)
        self.index = None
        self.chunks = []

    def create_faiss_index(self, chunks: List[str]) -> None:
        embeddings = self.embedder.encode(chunks, convert_to_tensor=False)
        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(np.array(embeddings, dtype='float32'))
        self.chunks = chunks

    def save_index(self) -> None:
        faiss.write_index(self.index, FAISS_INDEX_PATH)
        with open(CHUNKS_PATH, "wb") as f:
            pickle.dump(self.chunks, f)

    def load_index(self) -> bool:
        try:
            self.index = faiss.read_index(FAISS_INDEX_PATH)
            with open(CHUNKS_PATH, "rb") as f:
                self.chunks = pickle.load(f)
            return True
        except Exception:
            return False

    def search_chunks(self, query: str, k: int = TOP_K_RESULTS) -> List[str]:
        q_embed = self.embedder.encode([query], convert_to_tensor=False)
        D, I = self.index.search(np.array(q_embed, dtype='float32'), k)
        return [self.chunks[i] for i in I[0] if i < len(self.chunks)] 