# Backend - Ani-Stream-Ops API

> Production-grade FastAPI backend for anime streaming platform

## 📋 Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app creation
│   ├── config.py               # Settings & config
│   ├── models/
│   │   ├── __init__.py
│   │   ├── anime.py            # Anime models
│   │   └── episode.py          # Episode models
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── anime.py            # Anime endpoints
│   │   ├── episodes.py         # Episodes endpoints
│   │   └── health.py           # Health check
│   ├── services/
│   │   ├── __init__.py
│   │   └── anime_service.py    # Business logic
│   └── utils/
│       ├── __init__.py
│       └── logger.py           # Logging
├── tests/
│   ├── __init__.py
│   └── test_anime.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── main.py                     # Entry point
└── README.md
```

## 🚀 Quick Start

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

API: http://localhost:8000
Docs: http://localhost:8000/docs

## 📚 API Endpoints

- `GET /health` - Health check
- `GET /api/anime` - All anime
- `GET /api/anime/search` - Search anime
- `GET /api/anime/trending/top` - Trending
- `GET /api/anime/{id}` - Single anime
- `GET /api/anime/{id}/episodes` - Episodes

## 🐳 Docker

```bash
docker build -t ani-stream-api:latest .
docker run -p 8000:8000 ani-stream-api:latest
```
