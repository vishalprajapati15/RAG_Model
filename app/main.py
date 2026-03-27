from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.config import settings
from app.core.logging import setup_logging
from app.db.metadata_store import MetadataStore
from app.services.faiss_service import FAISSService
from app.api.routes import api_router
from app.evaluation.golden_set import get_golden_set, get_methodology

logger = setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    logger.info("Starting up RAG Backend...")
    app.state.metadata_store = MetadataStore()
    app.state.faiss_service = FAISSService()
    logger.info("Services initialized")
    yield
    # Shutdown
    logger.info("Shutting down...")


app = FastAPI(
    title=settings.app_name,
    description="RAG Backend for Neural Networks & Deep Learning Video Evaluation",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "message": "Neural Networks RAG Backend",
        "docs": "/docs",
        "seed_videos": list(settings.seed_videos.keys())
    }


@app.get("/evaluation/golden-set")
async def get_evaluation_set():
    """Get the 5 QA pairs for RAG evaluation"""
    qa_pairs = get_golden_set()
    return {
        "qa_pairs": [
            {
                "question": qa.question,
                "answer": qa.answer,
                "source": f"{qa.source_video} | {qa.timestamp}",
                "test_objective": qa.test_objective
            }
            for qa in qa_pairs
        ],
        "methodology": get_methodology()
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
# Trigger reload