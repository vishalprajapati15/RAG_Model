from fastapi import APIRouter, Depends
from app.models.schemas import HealthResponse
from app.api.dependencies import get_metadata_store, get_faiss_service

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check(
    metadata=Depends(get_metadata_store),
    faiss=Depends(get_faiss_service)
):
    stats = metadata.get_stats()
    faiss_stats = faiss.get_stats()
    
    return HealthResponse(
        status="healthy",
        faiss_index_loaded=faiss_stats["index_loaded"],
        total_videos=stats["total_videos"],
        total_chunks=stats["total_chunks"]
    )