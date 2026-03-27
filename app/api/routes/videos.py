from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from typing import List
from datetime import datetime
from app.models.schemas import VideoRequest, VideoResponse
from app.models.domain import Video
from app.services.transcript_fetcher import TranscriptFetcher
from app.services.chunker import TextChunker
from app.services.faiss_service import FAISSService
from app.api.dependencies import get_metadata_store, get_faiss_service
from app.core.exceptions import TranscriptNotFoundError
from app.config import settings

router = APIRouter()


def process_video_task(video_id: str, title: str, metadata, faiss: FAISSService):
    """Background task to process video"""
    try:
        # Fetch transcript
        transcript = TranscriptFetcher.fetch(video_id)
        
        # Chunk
        chunker = TextChunker()
        chunks = chunker.chunk_transcript(transcript, video_id)
        
        # Save metadata
        for chunk in chunks:
            chunk.video_id = video_id
        
        metadata.save_chunks(chunks)
        
        # Index in FAISS
        faiss.index_chunks(chunks)
        
        # Update video record
        video = Video(
            video_id=video_id,
            title=title or f"Video {video_id}",
            url=f"https://youtube.com/watch?v={video_id}",
            processed_at=datetime.now(),
            total_chunks=len(chunks)
        )
        metadata.save_video(video)
        
    except Exception as e:
        print(f"Error processing {video_id}: {e}")


@router.post("/process", response_model=VideoResponse)
async def process_video(
    request: VideoRequest,
    background_tasks: BackgroundTasks,
    metadata=Depends(get_metadata_store),
    faiss=Depends(get_faiss_service)
):
    """Submit video for processing (async)"""
    # Check if already processed
    existing = metadata.get_video(request.video_id)
    if existing and existing.processed_at:
        return VideoResponse(
            video_id=existing.video_id,
            title=existing.title,
            url=existing.url,
            status="already_processed",
            total_chunks=existing.total_chunks,
            processed_at=existing.processed_at
        )
    
    # Save pending video so it shows up in /list immediately as "pending"
    pending_video = Video(
        video_id=request.video_id,
        title=request.title or f"Video {request.video_id}",
        url=f"https://youtube.com/watch?v={request.video_id}",
        processed_at=None,
        total_chunks=0
    )
    metadata.save_video(pending_video)
    
    # Queue for processing
    background_tasks.add_task(
        process_video_task,
        request.video_id,
        request.title or f"Video {request.video_id}",
        metadata,
        faiss
    )
    
    return VideoResponse(
        video_id=request.video_id,
        title=request.title or f"Video {request.video_id}",
        url=f"https://youtube.com/watch?v={request.video_id}",
        status="processing_queued",
        total_chunks=0,
        processed_at=None
    )


@router.get("/list", response_model=List[VideoResponse])
async def list_videos(metadata=Depends(get_metadata_store)):
    """List all processed videos"""
    videos = metadata.get_all_videos()
    return [
        VideoResponse(
            video_id=v.video_id,
            title=v.title,
            url=v.url,
            status="processed" if v.processed_at else "pending",
            total_chunks=v.total_chunks,
            processed_at=v.processed_at
        )
        for v in videos
    ]


@router.post("/seed")
async def seed_videos(
    background_tasks: BackgroundTasks,
    metadata=Depends(get_metadata_store),
    faiss=Depends(get_faiss_service)
):
    """Process the 4 seed videos"""
    titles = {
        "aircAruvnKk": "3Blue1Brown - But what is a Neural Network?",
        "wjZofJX0v4M": "3Blue1Brown - Transformers, the tech behind LLMs",
        "fHF22Wxuyw4": "CampusX - What is Deep Learning? (Hindi)",
        "C6YtPJxNULA": "CodeWithHarry - All About ML & Deep Learning (Hindi)"
    }
    
    queued = []
    for name, vid in settings.seed_videos.items():
        title = titles.get(vid, name)
        
        # Save pending record so it shows up in /list immediately as "pending"
        pending_video = Video(
            video_id=vid,
            title=title,
            url=f"https://youtube.com/watch?v={vid}",
            processed_at=None,
            total_chunks=0
        )
        metadata.save_video(pending_video)
        
        background_tasks.add_task(
            process_video_task,
            vid,
            title,
            metadata,
            faiss
        )
        queued.append(vid)
    
    return {"message": f"Queued {len(queued)} videos for processing", "videos": queued}