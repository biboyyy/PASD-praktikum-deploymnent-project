from fastapi import APIRouter
from datetime import datetime, timezone

router = APIRouter()


@router.get("/", summary="Root endpoint")
async def root():
    return {
        "message": "Sentiment Analysis API v1.0",
        "docs": "/docs",
        "health": "/health"
    }


@router.get("/health", summary="Health check")
async def health_check():
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
