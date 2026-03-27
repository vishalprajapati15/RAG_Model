from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class VideoRequest(BaseModel):
    video_id: str = Field(..., description="YouTube video ID (e.g., aircAruvnKk)")
    title: Optional[str] = Field(None, description="Optional title for reference")


class VideoResponse(BaseModel):
    video_id: str
    title: str
    url: str
    status: str
    total_chunks: int
    processed_at: Optional[datetime] = None


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1, description="Search query")
    top_k: int = Field(default=5, ge=1, le=20, description="Number of results")
    filter_video_id: Optional[str] = Field(None, description="Filter by specific video")


class SearchResultItem(BaseModel):
    text: str
    video_id: str
    video_title: str
    start_time: float
    end_time: float
    score: float
    youtube_link: str


class SearchResponse(BaseModel):
    query: str
    results: List[SearchResultItem]
    total_found: int


class RAGQueryRequest(BaseModel):
    query: str = Field(..., min_length=1)
    top_k: int = Field(default=3, ge=1, le=10)


class RAGResponse(BaseModel):
    query: str
    context: List[SearchResultItem]
    answer_placeholder: str = "Generated answer would appear here (integrate with LLM)"


class HealthResponse(BaseModel):
    status: str
    faiss_index_loaded: bool
    total_videos: int
    total_chunks: int