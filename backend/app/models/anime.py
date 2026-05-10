"""Anime data models"""
from pydantic import BaseModel, Field
from typing import List


class Anime(BaseModel):
    """Anime model"""
    id: int = Field(..., description="Unique anime ID")
    title: str = Field(..., description="Anime title")
    genre: List[str] = Field(..., description="Anime genres")
    episodes: int = Field(..., description="Total episodes")
    rating: float = Field(..., ge=0, le=10, description="Rating 0-10")
    status: str = Field(..., description="ongoing or completed")
    description: str = Field(..., description="Anime description")
    thumbnail: str = Field(..., description="Thumbnail URL")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "Demon Slayer",
                "genre": ["Action", "Fantasy"],
                "episodes": 26,
                "rating": 9.1,
                "status": "completed",
                "description": "A young boy becomes a demon slayer...",
                "thumbnail": "https://via.placeholder.com/300x400"
            }
        }
