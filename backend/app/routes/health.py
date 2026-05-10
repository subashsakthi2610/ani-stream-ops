"""Health check endpoint"""
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str
    service: str


@router.get("/health", response_model=HealthResponse)
def health_check():
    """Health check endpoint for Kubernetes probes"""
    return {"status": "healthy", "service": "ani-stream-api"}
