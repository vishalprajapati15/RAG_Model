from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
from app.config import settings


class Embedder:
    _instance = None
    
    def __new__(cls):
        # Singleton pattern to avoid reloading model
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self.model = SentenceTransformer(settings.embedding_model)
        self.dimension = self.model.get_sentence_embedding_dimension()
        self._initialized = True
    
    def encode(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for list of texts"""
        return self.model.encode(
            texts, 
            convert_to_numpy=True,
            show_progress_bar=False
        )
    
    def encode_single(self, text: str) -> np.ndarray:
        """Generate embedding for single text"""
        return self.model.encode([text], convert_to_numpy=True)[0]