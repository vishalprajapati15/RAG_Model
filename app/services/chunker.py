from typing import List
from app.models.domain import Chunk
from app.config import settings
import uuid


class TextChunker:
    def __init__(self):
        self.chunk_size = settings.chunk_size
        self.overlap = settings.chunk_overlap
    
    def chunk_transcript(self, transcript: List[dict], video_id: str) -> List[Chunk]:
        """
        Chunk transcript with overlap, preserving temporal metadata.
        Each chunk contains continuous transcript segments.
        """
        chunks = []
        current_text = []
        current_start = None
        current_end = None
        current_length = 0
        
        for entry in transcript:
            text = entry['text']
            start = entry['start']
            duration = entry.get('duration', 0)
            end = start + duration
            
            if current_start is None:
                current_start = start
            
            # If adding this text exceeds chunk_size, save current chunk
            if current_length + len(text) > self.chunk_size and current_text:
                chunk = Chunk(
                    id=str(uuid.uuid4()),
                    video_id=video_id,
                    text=" ".join(current_text),
                    start_time=current_start,
                    end_time=current_end or start
                )
                chunks.append(chunk)
                
                # Start new chunk with overlap
                overlap_text = current_text[-self.overlap:] if len(current_text) > self.overlap else current_text
                current_text = overlap_text + [text]
                current_length = sum(len(t) for t in current_text)
                
                # Fixed bug: overlap_text is a list of strings, so we approximate overlap duration
                current_start = chunks[-1].end_time - 5.0
            else:
                current_text.append(text)
                current_length += len(text)
            
            current_end = end
        
        # Add remaining text as final chunk
        if current_text:
            chunk = Chunk(
                id=str(uuid.uuid4()),
                video_id=video_id,
                text=" ".join(current_text),
                start_time=current_start or 0,
                end_time=current_end or 0
            )
            chunks.append(chunk)
        
        return chunks