"""Episode endpoints"""
from fastapi import APIRouter, HTTPException
from typing import List
from app.models.episode import Episode
from app.models.anime import Anime
from app.services.anime_service import AnimeService

router = APIRouter(prefix="/anime", tags=["episodes"])


@router.get("/{anime_id}/episodes", response_model=List[Episode])
def get_episodes(anime_id: int):
    """Get episodes for an anime"""
    # Verify anime exists
    anime = AnimeService.get_anime_by_id(anime_id)
    if not anime:
        raise HTTPException(status_code=404, detail=f"Anime {anime_id} not found")
    
    return AnimeService.get_episodes(anime_id)
