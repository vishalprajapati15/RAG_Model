import faiss
import numpy as np
import pickle
from pathlib import Path
from typing import List, Tuple, Optional
from app.config import settings


class FAISSStore:
    def __init__(self):
        self.index_path = settings.faiss_index_dir / "index.faiss"
        self.mapping_path = settings.faiss_index_dir / "mapping.pkl"
        self.dimension = 384  # all-MiniLM-L6-v2 dimension
        self.index = None
        self.id_to_chunk: dict = {}
        self._load_or_create()
    
    def _load_or_create(self):
        settings.faiss_index_dir.mkdir(parents=True, exist_ok=True)
        
        if self.index_path.exists() and self.mapping_path.exists():
            self.index = faiss.read_index(str(self.index_path))
            with open(self.mapping_path, 'rb') as f:
                self.id_to_chunk = pickle.load(f)
        else:
            # Create new flat L2 index (exact search for small dataset)
            self.index = faiss.IndexFlatL2(self.dimension)
            self.id_to_chunk = {}
    
    def add_embeddings(self, embeddings: np.ndarray, chunk_ids: List[str]):
        """Add embeddings to FAISS index"""
        if len(embeddings) != len(chunk_ids):
            raise ValueError("Embeddings and chunk_ids must have same length")
        
        # Normalize for cosine similarity (convert to IP index)
        faiss.normalize_L2(embeddings)
        
        start_idx = self.index.ntotal
        self.index.add(embeddings)
        
        # Update mapping
        for i, chunk_id in enumerate(chunk_ids):
            self.id_to_chunk[start_idx + i] = chunk_id
        
        self._save()
    
    def search(self, query_embedding: np.ndarray, k: int = 5) -> List[Tuple[str, float]]:
        """Search FAISS index, returns (chunk_id, score) tuples"""
        if self.index is None or self.index.ntotal == 0:
            return []
        
        # Normalize query
        faiss.normalize_L2(query_embedding.reshape(1, -1))
        
        # Search (using inner product for cosine similarity)
        distances, indices = self.index.search(
            query_embedding.reshape(1, -1), k
        )
        
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx != -1 and idx in self.id_to_chunk:
                # Convert distance to similarity score (IP returns similarities)
                chunk_id = self.id_to_chunk[idx]
                results.append((chunk_id, float(dist)))
        
        return results
    
    def _save(self):
        faiss.write_index(self.index, str(self.index_path))
        with open(self.mapping_path, 'wb') as f:
            pickle.dump(self.id_to_chunk, f)
    
    def is_loaded(self) -> bool:
        return self.index is not None and self.index.ntotal > 0
    
    def get_total_vectors(self) -> int:
        return self.index.ntotal if self.index else 0