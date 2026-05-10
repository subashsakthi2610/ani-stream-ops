// App.jsx — Root component with routing
import { useState, useEffect } from "react";
import Navbar from "./components/Navbar";
import AnimeCard from "./components/AnimeCard";
import AnimeModal from "./components/AnimeModal";
import { fetchAllAnime, fetchTrending, searchAnime } from "./api/animeApi";
import "./App.css";

export default function App() {
  const [animeList, setAnimeList] = useState([]);
  const [trending, setTrending] = useState([]);
  const [selected, setSelected] = useState(null);   // currently open anime
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeFilter, setActiveFilter] = useState("all");

  // Load initial data
  useEffect(() => {
    async function load() {
      try {
        setLoading(true);
        const [all, top] = await Promise.all([fetchAllAnime(), fetchTrending()]);
        setAnimeList(all);
        setTrending(top);
      } catch (err) {
        setError("Failed to load anime. Please try again.");
      } finally {
        setLoading(false);
      }
    }
    load();
  }, []);

  // Search handler with debounce
  useEffect(() => {
    if (!query.trim()) {
      fetchAllAnime().then(setAnimeList).catch(console.error);
      return;
    }
    const timer = setTimeout(async () => {
      try {
        const results = await searchAnime(query);
        setAnimeList(results);
      } catch {
        setError("Search failed.");
      }
    }, 400);
    return () => clearTimeout(timer);
  }, [query]);

  // Filter by status
  const filtered = animeList.filter((a) => {
    if (activeFilter === "all") return true;
    return a.status === activeFilter;
  });

  return (
    <div className="app">
      <Navbar query={query} onSearch={setQuery} />

      {/* Hero Banner */}
      <section className="hero">
        <div className="hero-content">
          <span className="hero-badge">🔥 Trending Now</span>
          <h1>Watch the Best<br /><span className="gradient-text">Anime</span> Online</h1>
          <p>Stream thousands of episodes — free, fast, and in HD.</p>
        </div>
      </section>

      <main className="main-content">

        {/* Trending Row */}
        {!query && trending.length > 0 && (
          <section className="section">
            <h2 className="section-title">⭐ Top Rated</h2>
            <div className="anime-row">
              {trending.map((anime) => (
                <AnimeCard
                  key={anime.id}
                  anime={anime}
                  onClick={() => setSelected(anime)}
                  compact
                />
              ))}
            </div>
          </section>
        )}

        {/* Filter Tabs */}
        <section className="section">
          <div className="filter-tabs">
            {["all", "ongoing", "completed"].map((f) => (
              <button
                key={f}
                className={`tab ${activeFilter === f ? "active" : ""}`}
                onClick={() => setActiveFilter(f)}
              >
                {f.charAt(0).toUpperCase() + f.slice(1)}
              </button>
            ))}
          </div>

          {/* Anime Grid */}
          {loading ? (
            <div className="loading">Loading anime...</div>
          ) : error ? (
            <div className="error">{error}</div>
          ) : filtered.length === 0 ? (
            <div className="empty">No anime found. Try a different search.</div>
          ) : (
            <div className="anime-grid">
              {filtered.map((anime) => (
                <AnimeCard
                  key={anime.id}
                  anime={anime}
                  onClick={() => setSelected(anime)}
                />
              ))}
            </div>
          )}
        </section>
      </main>

      {/* Detail Modal */}
      {selected && (
        <AnimeModal anime={selected} onClose={() => setSelected(null)} />
      )}
    </div>
  );
}
