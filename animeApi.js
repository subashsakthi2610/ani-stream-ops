// api/animeApi.js — All API calls to the Python backend

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

async function apiFetch(path) {
  const res = await fetch(`${API_BASE}${path}`);
  if (!res.ok) throw new Error(`API error ${res.status}: ${path}`);
  return res.json();
}

export const fetchAllAnime = (genre, status) => {
  const params = new URLSearchParams();
  if (genre) params.append("genre", genre);
  if (status) params.append("status", status);
  const qs = params.toString();
  return apiFetch(`/api/anime${qs ? "?" + qs : ""}`);
};

export const fetchTrending = (limit = 5) =>
  apiFetch(`/api/anime/trending/top?limit=${limit}`);

export const searchAnime = (q) =>
  apiFetch(`/api/anime/search?q=${encodeURIComponent(q)}`);

export const fetchAnime = (id) =>
  apiFetch(`/api/anime/${id}`);

export const fetchEpisodes = (animeId) =>
  apiFetch(`/api/anime/${animeId}/episodes`);
