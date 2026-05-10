// components/AnimeCard.jsx
export default function AnimeCard({ anime, onClick, compact = false }) {
  return (
    <div
      className={`anime-card ${compact ? "compact" : ""}`}
      onClick={onClick}
      role="button"
      tabIndex={0}
      onKeyDown={(e) => e.key === "Enter" && onClick()}
    >
      <div className="card-thumbnail">
        <img src={anime.thumbnail} alt={anime.title} loading="lazy" />
        <span className={`status-badge ${anime.status}`}>
          {anime.status === "ongoing" ? "🟢 Ongoing" : "✅ Completed"}
        </span>
        <div className="card-overlay">
          <button className="play-btn">▶ Watch Now</button>
        </div>
      </div>
      <div className="card-info">
        <h3 className="card-title">{anime.title}</h3>
        <div className="card-meta">
          <span className="rating">⭐ {anime.rating}</span>
          <span className="episodes">{anime.episodes} eps</span>
        </div>
        <div className="genres">
          {anime.genre.map((g) => (
            <span key={g} className="genre-tag">{g}</span>
          ))}
        </div>
      </div>
    </div>
  );
}
