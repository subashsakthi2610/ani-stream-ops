"""
=============================================================
  Ani-Stream-Ops — Python FastAPI Backend
  Endpoints: anime catalog, search, episodes, health
=============================================================
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import logging
import os

# ─────────────────────────────────────────────
# LOGGING
# ─────────────────────────────────────────────
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

# ─────────────────────────────────────────────
# APP SETUP
# ─────────────────────────────────────────────
app = FastAPI(
    title="Ani-Stream-Ops API",
    description="Backend API for the Ani-Stream-Ops anime streaming platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Restrict to your domain in production
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────────────────────────────
# MODELS
# ─────────────────────────────────────────────
class Anime(BaseModel):
    id: int
    title: str
    genre: list[str]
    episodes: int
    rating: float
    status: str          # "ongoing" | "completed"
    description: str
    thumbnail: str

class Episode(BaseModel):
    id: int
    anime_id: int
    episode_number: int
    title: str
    duration_minutes: int
    stream_url: str

# ─────────────────────────────────────────────
# MOCK DATABASE
# Replace with real DB (MySQL/PostgreSQL) in production
# ─────────────────────────────────────────────
ANIME_DB: list[Anime] = [
    Anime(id=1, title="Demon Slayer", genre=["Action", "Fantasy"],
          episodes=26, rating=9.1, status="completed",
          description="A young boy becomes a demon slayer after his family is slaughtered.",
          thumbnail="https://via.placeholder.com/300x400?text=Demon+Slayer"),
    Anime(id=2, title="Attack on Titan", genre=["Action", "Drama"],
          episodes=87, rating=9.0, status="completed",
          description="Humanity fights for survival against giant humanoid Titans.",
          thumbnail="https://via.placeholder.com/300x400?text=Attack+on+Titan"),
    Anime(id=3, title="Jujutsu Kaisen", genre=["Action", "Supernatural"],
          episodes=24, rating=8.7, status="ongoing",
          description="A student joins a secret school of sorcerers to fight cursed spirits.",
          thumbnail="https://via.placeholder.com/300x400?text=Jujutsu+Kaisen"),
    Anime(id=4, title="One Piece", genre=["Adventure", "Comedy"],
          episodes=1000, rating=9.2, status="ongoing",
          description="A young pirate searches for the world's ultimate treasure.",
          thumbnail="https://via.placeholder.com/300x400?text=One+Piece"),
    Anime(id=5, title="Fullmetal Alchemist", genre=["Adventure", "Drama"],
          episodes=64, rating=9.3, status="completed",
          description="Two brothers use alchemy to search for the Philosopher's Stone.",
          thumbnail="https://via.placeholder.com/300x400?text=FMA+Brotherhood"),
    Anime(id=6, title="Naruto Shippuden", genre=["Action", "Adventure"],
          episodes=500, rating=8.8, status="completed",
          description="A young ninja strives to become the greatest in his village.",
          thumbnail="https://via.placeholder.com/300x400?text=Naruto"),
]

EPISODES_DB: list[Episode] = [
    Episode(id=1, anime_id=1, episode_number=1, title="Cruelty",
            duration_minutes=24, stream_url="https://stream.example.com/ds/ep1"),
    Episode(id=2, anime_id=1, episode_number=2, title="Trainer Sakonji Urokodaki",
            duration_minutes=24, stream_url="https://stream.example.com/ds/ep2"),
    Episode(id=3, anime_id=2, episode_number=1, title="To You, 2000 Years Later",
            duration_minutes=24, stream_url="https://stream.example.com/aot/ep1"),
    Episode(id=4, anime_id=3, episode_number=1, title="Ryomen Sukuna",
            duration_minutes=24, stream_url="https://stream.example.com/jjk/ep1"),
]

# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

@app.get("/health")
def health_check():
    """Health check endpoint — used by K8s readiness/liveness probes."""
    return {"status": "healthy", "service": "ani-stream-api"}


@app.get("/api/anime", response_model=list[Anime])
def get_all_anime(
    genre: Optional[str] = Query(None, description="Filter by genre"),
    status: Optional[str] = Query(None, description="Filter by status: ongoing | completed"),
    limit: int = Query(20, le=100, description="Max results to return"),
):
    """Return the full anime catalog with optional filters."""
    results = ANIME_DB

    if genre:
        results = [a for a in results if genre.lower() in [g.lower() for g in a.genre]]
    if status:
        results = [a for a in results if a.status == status.lower()]

    logger.info(f"GET /api/anime — returned {len(results[:limit])} results")
    return results[:limit]


@app.get("/api/anime/search", response_model=list[Anime])
def search_anime(q: str = Query(..., min_length=1, description="Search query")):
    """Search anime by title."""
    query = q.lower()
    results = [a for a in ANIME_DB if query in a.title.lower()]
    logger.info(f"GET /api/anime/search?q={q} — {len(results)} results")
    return results


@app.get("/api/anime/{anime_id}", response_model=Anime)
def get_anime(anime_id: int):
    """Get a single anime by ID."""
    anime = next((a for a in ANIME_DB if a.id == anime_id), None)
    if not anime:
        raise HTTPException(status_code=404, detail=f"Anime with id {anime_id} not found")
    return anime


@app.get("/api/anime/{anime_id}/episodes", response_model=list[Episode])
def get_episodes(anime_id: int):
    """Get all episodes for a given anime."""
    # Verify anime exists first
    anime = next((a for a in ANIME_DB if a.id == anime_id), None)
    if not anime:
        raise HTTPException(status_code=404, detail=f"Anime with id {anime_id} not found")

    episodes = [e for e in EPISODES_DB if e.anime_id == anime_id]
    logger.info(f"GET /api/anime/{anime_id}/episodes — {len(episodes)} episodes")
    return episodes


@app.get("/api/anime/trending/top", response_model=list[Anime])
def get_trending(limit: int = Query(5, le=10)):
    """Return top trending anime sorted by rating."""
    sorted_anime = sorted(ANIME_DB, key=lambda a: a.rating, reverse=True)
    return sorted_anime[:limit]


# ─────────────────────────────────────────────
# ENTRYPOINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
