from fastapi import Request
from app.db.metadata_store import MetadataStore
from app.services.faiss_service import FAISSService


def get_metadata_store(request: Request) -> MetadataStore:
    return request.app.state.metadata_store


def get_faiss_service(request: Request) -> FAISSService:
    return request.app.state.faiss_service