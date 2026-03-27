from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
from typing import List, Dict, Any
from app.core.exceptions import TranscriptNotFoundError


class TranscriptFetcher:
    @staticmethod
    def fetch(video_id: str) -> List[Dict[str, Any]]:
        """
        Fetch transcript from YouTube video.
        Returns list of dicts with 'text', 'start', 'duration'
        """
        try:
            if hasattr(YouTubeTranscriptApi, 'get_transcript'):
                transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
                return transcript_list
            else:
                transcript_obj = YouTubeTranscriptApi().fetch(video_id)
                return [{"text": t.text, "start": t.start, "duration": t.duration} for t in transcript_obj]
        except TranscriptsDisabled:
            raise TranscriptNotFoundError(
                f"Transcripts are disabled for video {video_id}"
            )
        except NoTranscriptFound:
            raise TranscriptNotFoundError(
                f"No transcript found for video {video_id}"
            )
        except Exception as e:
            raise TranscriptNotFoundError(
                f"Failed to fetch transcript for {video_id}: {str(e)}"
            )
    
    @staticmethod
    def format_time(seconds: float) -> str:
        """Convert seconds to MM:SS format"""
        mins = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{mins}:{secs:02d}"