"""
API v1 Router Aggregator
"""

from fastapi import APIRouter
from app.api.v1.contact import router as contact_router
from app.api.v1.milestones import router as milestones_router
from app.api.v1.health import router as health_router

api_v1_router = APIRouter()
api_v1_router.include_router(contact_router)
api_v1_router.include_router(milestones_router)
api_v1_router.include_router(health_router)

