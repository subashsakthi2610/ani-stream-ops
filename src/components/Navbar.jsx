// components/Navbar.jsx
export default function Navbar({ query, onSearch }) {
  return (
    <nav className="navbar">
      <div className="nav-brand">
        <span className="logo">🎌</span>
        <span className="brand-name">AniStream<span className="brand-ops">Ops</span></span>
      </div>
      <div className="nav-search">
        <input
          type="text"
          placeholder="Search anime..."
          value={query}
          onChange={(e) => onSearch(e.target.value)}
          className="search-input"
        />
        {query && (
          <button className="clear-btn" onClick={() => onSearch("")}>✕</button>
        )}
      </div>
      <div className="nav-links">
        <a href="#" className="nav-link">Home</a>
        <a href="#" className="nav-link">My List</a>
        <button className="nav-btn">Sign In</button>
      </div>
    </nav>
  );
}
