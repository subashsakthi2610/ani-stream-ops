"""Episode data models"""
from pydantic import BaseModel, Field


class Episode(BaseModel):
    """Episode model"""
    id: int = Field(..., description="Episode ID")
    anime_id: int = Field(..., description="Parent anime ID")
    episode_number: int = Field(..., description="Episode number")
    title: str = Field(..., description="Episode title")
    duration_minutes: int = Field(..., description="Duration in minutes")
    stream_url: str = Field(..., description="Streaming URL")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "anime_id": 1,
                "episode_number": 1,
                "title": "Cruelty",
                "duration_minutes": 24,
                "stream_url": "https://stream.example.com/ds/ep1"
            }
        }
