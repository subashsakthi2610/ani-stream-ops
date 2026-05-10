# Frontend - Ani-Stream-Ops React App

> Production-grade React frontend for anime streaming platform

## 📋 Structure

```
frontend/
├── src/
│   ├── main.jsx                # Entry point
│   ├── App.jsx                 # Root component
│   ├── App.css
│   ├── components/             # Reusable components
│   │   ├── Navbar.jsx
│   │   ├── AnimeCard.jsx
│   │   └── AnimeModal.jsx
│   ├── pages/                  # Page components
│   │   └── Home.jsx
│   ├── hooks/                  # Custom hooks
│   ├── api/                    # API client
│   │   └── animeApi.js
│   ├── styles/                 # Global styles
│   └── config/                 # Frontend config
│       └── constants.js
├── public/                     # Static assets
├── index.html
├── vite.config.js
├── package.json
├── Dockerfile
├── nginx.conf
├── .env.example
└── README.md
```

## 🚀 Quick Start

```bash
npm install
VITE_API_URL=http://localhost:8000 npm run dev
```

App: http://localhost:5173

## 🛠 Available Scripts

- `npm run dev` - Start dev server
- `npm run build` - Production build
- `npm run preview` - Preview production build

## 🐳 Docker

```bash
docker build -t ani-stream-frontend:latest .
docker run -p 80:80 ani-stream-frontend:latest
```
