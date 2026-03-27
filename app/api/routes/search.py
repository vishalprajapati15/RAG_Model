from fastapi import APIRouter, Depends, HTTPException
from app.models.schemas import SearchRequest, SearchResponse, RAGQueryRequest, RAGResponse, SearchResultItem
from app.api.dependencies import get_metadata_store, get_faiss_service
from app.services.transcript_fetcher import TranscriptFetcher

router = APIRouter()


@router.post("/semantic", response_model=SearchResponse)
async def semantic_search(
    request: SearchRequest,
    metadata=Depends(get_metadata_store),
    faiss=Depends(get_faiss_service)
):
    """Semantic search across video transcripts"""
    results = faiss.search(
        request.query, 
        top_k=request.top_k,
        video_filter=request.filter_video_id
    )
    
    items = []
    for r in results:
        video = metadata.get_video(r.chunk.video_id)
        items.append(SearchResultItem(
            text=r.chunk.text,
            video_id=r.chunk.video_id,
            video_title=video.title if video else "Unknown",
            start_time=r.chunk.start_time,
            end_time=r.chunk.end_time,
            score=r.score,
            youtube_link=f"https://youtube.com/watch?v={r.chunk.video_id}&t={int(r.chunk.start_time)}"
        ))
    
    return SearchResponse(
        query=request.query,
        results=items,
        total_found=len(items)
    )


@router.post("/rag", response_model=RAGResponse)
async def rag_query(
    request: RAGQueryRequest,
    metadata=Depends(get_metadata_store),
    faiss=Depends(get_faiss_service)
):
    """
    RAG endpoint: Retrieve context for generation.
    (Generation step would connect to LLM API)
    """
    results = faiss.search(request.query, top_k=request.top_k)
    
    # Format context
    context = []
    
    for r in results:
        video = metadata.get_video(r.chunk.video_id)
        context.append(SearchResultItem(
            text=r.chunk.text,
            video_id=r.chunk.video_id,
            video_title=video.title if video else "Unknown",
            start_time=r.chunk.start_time,
            end_time=r.chunk.end_time,
            score=r.score,
            youtube_link=f"https://youtube.com/watch?v={r.chunk.video_id}&t={int(r.chunk.start_time)}"
        ))
    
    return RAGResponse(
        query=request.query,
        context=context
    )