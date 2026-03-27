from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class Video:
    video_id: str
    title: str
    url: str
    processed_at: Optional[datetime] = None
    total_chunks: int = 0


@dataclass
class Chunk:
    id: str
    video_id: str
    text: str
    start_time: float
    end_time: float
    embedding: Optional[List[float]] = None


@dataclass
class SearchResult:
    chunk: Chunk
    score: float
    rank: int