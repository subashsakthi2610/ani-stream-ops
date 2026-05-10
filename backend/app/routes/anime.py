"""Anime endpoints"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from app.models.anime import Anime
from app.services.anime_service import AnimeService

router = APIRouter(prefix="/anime", tags=["anime"])


@router.get("/", response_model=List[Anime])
def get_all_anime(
    genre: Optional[str] = Query(None, description="Filter by genre"),
    status: Optional[str] = Query(None, description="Filter by status"),
    limit: int = Query(20, le=100, description="Max results"),
):
    """Get all anime with optional filters"""
    return AnimeService.get_all_anime(genre, status, limit)


@router.get("/search", response_model=List[Anime])
def search_anime(q: str = Query(..., min_length=1, description="Search query")):
    """Search anime by title"""
    return AnimeService.search_anime(q)


@router.get("/trending/top", response_model=List[Anime])
def get_trending(limit: int = Query(5, le=10, description="Max results")):
    """Get top-rated trending anime"""
    return AnimeService.get_trending(limit)


@router.get("/{anime_id}", response_model=Anime)
def get_anime(anime_id: int):
    """Get single anime by ID"""
    anime = AnimeService.get_anime_by_id(anime_id)
    if not anime:
        raise HTTPException(status_code=404, detail=f"Anime {anime_id} not found")
    return anime
