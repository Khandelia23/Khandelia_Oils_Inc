"""
API v1 — System Health & Diagnostics Endpoints
"""

from fastapi import APIRouter
from app.config import settings

router = APIRouter(prefix="/health", tags=["Health & Diagnostics"])


@router.get("")
def health_check():
    """Returns application health status, version, and operational environment."""
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
        "environment": settings.ENVIRONMENT
    }

