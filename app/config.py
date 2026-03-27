from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    app_name: str = "NeuralNetworksRAG"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Model settings
    embedding_model: str = "all-MiniLM-L6-v2"
    chunk_size: int = 512
    chunk_overlap: int = 50
    top_k: int = 5
    
    # Paths
    data_dir: Path = Path("./data")
    faiss_index_dir: Path = Path("./data/faiss_index")
    chunks_dir: Path = Path("./data/chunks")
    metadata_db: Path = Path("./data/metadata.db")
    
    # YouTube Videos (Initial Dataset)
    seed_videos: dict = {
        "3b1b_neural_networks": "aircAruvnKk",
        "3b1b_transformers": "wjZofJX0v4M",
        "campusx_deep_learning": "fHF22Wxuyw4",
        "codewithharry_ml_dl": "C6YtPJxNULA"
    }
    
    class Config:
        env_file = ".env"


settings = Settings()