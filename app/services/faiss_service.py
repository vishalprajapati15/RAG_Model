from typing import List, Tuple
import numpy as np
from app.db.faiss_store import FAISSStore
from app.db.metadata_store import MetadataStore
from app.services.embedder import Embedder
from app.models.domain import SearchResult, Chunk


class FAISSService:
    def __init__(self):
        self.store = FAISSStore()
        self.metadata = MetadataStore()
        self.embedder = Embedder()
    
    def index_chunks(self, chunks: List[Chunk]):
        """Index chunks in FAISS"""
        if not chunks:
            return
        
        texts = [chunk.text for chunk in chunks]
        embeddings = self.embedder.encode(texts)
        
        chunk_ids = [chunk.id for chunk in chunks]
        self.store.add_embeddings(embeddings, chunk_ids)
    
    def search(self, query: str, top_k: int = 5, 
               video_filter: str = None) -> List[SearchResult]:
        """Search across indexed chunks"""
        query_embedding = self.embedder.encode_single(query)
        results = self.store.search(
            np.array(query_embedding), 
            k=top_k * 2  # Fetch extra for filtering
        )
        
        search_results = []
        for rank, (chunk_id, score) in enumerate(results, 1):
            chunk = self.metadata.get_chunk(chunk_id)
            if chunk:
                if video_filter and chunk.video_id != video_filter:
                    continue
                search_results.append(SearchResult(
                    chunk=chunk,
                    score=score,
                    rank=rank
                ))
            
            if len(search_results) >= top_k:
                break
        
        return search_results
    
    def get_stats(self):
        return {
            "vectors_in_index": self.store.get_total_vectors(),
            "index_loaded": self.store.is_loaded()
        }