import sqlite3
import json
from pathlib import Path
from typing import List, Optional, Dict, Any
from app.models.domain import Video, Chunk
from app.config import settings


class MetadataStore:
    def __init__(self):
        self.db_path = settings.metadata_db
        self._init_db()
    
    def _init_db(self):
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS videos (
                    video_id TEXT PRIMARY KEY,
                    title TEXT,
                    url TEXT,
                    processed_at TIMESTAMP,
                    total_chunks INTEGER DEFAULT 0
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS chunks (
                    chunk_id TEXT PRIMARY KEY,
                    video_id TEXT,
                    text TEXT,
                    start_time REAL,
                    end_time REAL,
                    FOREIGN KEY (video_id) REFERENCES videos(video_id)
                )
            """)
            conn.commit()
    
    def save_video(self, video: Video):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """INSERT OR REPLACE INTO videos 
                   (video_id, title, url, processed_at, total_chunks) 
                   VALUES (?, ?, ?, ?, ?)""",
                (video.video_id, video.title, video.url, 
                 video.processed_at, video.total_chunks)
            )
            conn.commit()
    
    def save_chunks(self, chunks: List[Chunk]):
        with sqlite3.connect(self.db_path) as conn:
            for chunk in chunks:
                conn.execute(
                    """INSERT OR REPLACE INTO chunks 
                       (chunk_id, video_id, text, start_time, end_time) 
                       VALUES (?, ?, ?, ?, ?)""",
                    (chunk.id, chunk.video_id, chunk.text, 
                     chunk.start_time, chunk.end_time)
                )
            conn.commit()
    
    def get_video(self, video_id: str) -> Optional[Video]:
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT * FROM videos WHERE video_id = ?", 
                (video_id,)
            ).fetchone()
            if row:
                return Video(
                    video_id=row[0],
                    title=row[1],
                    url=row[2],
                    processed_at=row[3],
                    total_chunks=row[4]
                )
            return None
    
    def get_chunk(self, chunk_id: str) -> Optional[Chunk]:
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT * FROM chunks WHERE chunk_id = ?", 
                (chunk_id,)
            ).fetchone()
            if row:
                return Chunk(
                    id=row[0],
                    video_id=row[1],
                    text=row[2],
                    start_time=row[3],
                    end_time=row[4]
                )
            return None
    
    def get_all_videos(self) -> List[Video]:
        with sqlite3.connect(self.db_path) as conn:
            rows = conn.execute("SELECT * FROM videos").fetchall()
            return [
                Video(
                    video_id=row[0],
                    title=row[1],
                    url=row[2],
                    processed_at=row[3],
                    total_chunks=row[4]
                )
                for row in rows
            ]
    
    def get_stats(self) -> Dict[str, Any]:
        with sqlite3.connect(self.db_path) as conn:
            video_count = conn.execute(
                "SELECT COUNT(*) FROM videos"
            ).fetchone()[0]
            chunk_count = conn.execute(
                "SELECT COUNT(*) FROM chunks"
            ).fetchone()[0]
            return {
                "total_videos": video_count,
                "total_chunks": chunk_count
            }