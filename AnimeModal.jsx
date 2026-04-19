// components/AnimeModal.jsx
import { useState, useEffect } from "react";
import { fetchEpisodes } from "../api/animeApi";

export default function AnimeModal({ anime, onClose }) {
  const [episodes, setEpisodes] = useState([]);
  const [loadingEps, setLoadingEps] = useState(true);

  useEffect(() => {
    fetchEpisodes(anime.id)
      .then(setEpisodes)
      .catch(console.error)
      .finally(() => setLoadingEps(false));
  }, [anime.id]);

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal" onClick={(e) => e.stopPropagation()}>
        <button className="modal-close" onClick={onClose}>✕</button>

        <div className="modal-header">
          <img src={anime.thumbnail} alt={anime.title} className="modal-thumb" />
          <div className="modal-info">
            <h2 className="modal-title">{anime.title}</h2>
            <div className="modal-meta">
              <span>⭐ {anime.rating}</span>
              <span>📺 {anime.episodes} Episodes</span>
              <span className={`status-badge ${anime.status}`}>
                {anime.status === "ongoing" ? "🟢 Ongoing" : "✅ Completed"}
              </span>
            </div>
            <div className="genres">
              {anime.genre.map((g) => (
                <span key={g} className="genre-tag">{g}</span>
              ))}
            </div>
            <p className="modal-description">{anime.description}</p>
            <button className="watch-btn">▶ Start Watching</button>
          </div>
        </div>

        <div className="modal-episodes">
          <h3>Episodes</h3>
          {loadingEps ? (
            <p>Loading episodes...</p>
          ) : episodes.length === 0 ? (
            <p className="no-episodes">No episodes available yet.</p>
          ) : (
            <ul className="episode-list">
              {episodes.map((ep) => (
                <li key={ep.id} className="episode-item">
                  <span className="ep-number">EP {ep.episode_number}</span>
                  <span className="ep-title">{ep.title}</span>
                  <span className="ep-duration">{ep.duration_minutes} min</span>
                  <button className="ep-play">▶</button>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
}
