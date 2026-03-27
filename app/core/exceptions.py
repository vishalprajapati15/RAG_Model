class RAGException(Exception):
    """Base exception for RAG system"""
    pass


class TranscriptNotFoundError(RAGException):
    """Raised when YouTube transcript is unavailable"""
    pass


class VideoNotProcessedError(RAGException):
    """Raised when video hasn't been processed yet"""
    pass


class IndexNotFoundError(RAGException):
    """Raised when FAISS index doesn't exist"""
    pass