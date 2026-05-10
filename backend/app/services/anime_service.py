"""Anime service - business logic"""
from typing import Optional, List
from app.models.anime import Anime
from app.models.episode import Episode
from app.utils.logger import logger


# Mock database
ANIME_DB: List[Anime] = [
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

EPISODES_DB: List[Episode] = [
    Episode(id=1, anime_id=1, episode_number=1, title="Cruelty",
            duration_minutes=24, stream_url="https://stream.example.com/ds/ep1"),
    Episode(id=2, anime_id=1, episode_number=2, title="Trainer Sakonji Urokodaki",
            duration_minutes=24, stream_url="https://stream.example.com/ds/ep2"),
    Episode(id=3, anime_id=2, episode_number=1, title="To You, 2000 Years Later",
            duration_minutes=24, stream_url="https://stream.example.com/aot/ep1"),
    Episode(id=4, anime_id=3, episode_number=1, title="Ryomen Sukuna",
            duration_minutes=24, stream_url="https://stream.example.com/jjk/ep1"),
]


class AnimeService:
    """Business logic for anime operations"""
    
    @staticmethod
    def get_all_anime(genre: Optional[str] = None, status: Optional[str] = None, limit: int = 20) -> List[Anime]:
        """Get all anime with optional filtering"""
        results = ANIME_DB
        
        if genre:
            results = [a for a in results if genre.lower() in [g.lower() for g in a.genre]]
        
        if status:
            results = [a for a in results if a.status == status.lower()]
        
        logger.info(f"Retrieved {len(results[:limit])} anime")
        return results[:limit]
    
    @staticmethod
    def search_anime(query: str) -> List[Anime]:
        """Search anime by title"""
        q = query.lower()
        results = [a for a in ANIME_DB if q in a.title.lower()]
        logger.info(f"Search '{query}' returned {len(results)} results")
        return results
    
    @staticmethod
    def get_anime_by_id(anime_id: int) -> Optional[Anime]:
        """Get single anime by ID"""
        for anime in ANIME_DB:
            if anime.id == anime_id:
                return anime
        return None
    
    @staticmethod
    def get_trending(limit: int = 5) -> List[Anime]:
        """Get top-rated anime"""
        sorted_anime = sorted(ANIME_DB, key=lambda a: a.rating, reverse=True)
        logger.info(f"Retrieved {limit} trending anime")
        return sorted_anime[:limit]
    
    @staticmethod
    def get_episodes(anime_id: int) -> List[Episode]:
        """Get episodes for an anime"""
        episodes = [e for e in EPISODES_DB if e.anime_id == anime_id]
        logger.info(f"Retrieved {len(episodes)} episodes for anime {anime_id}")
        return episodes
