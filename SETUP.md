# Ani-Stream-Ops Complete Setup Guide

## 🚀 Quick Start

### Option 1: Local Development

**Terminal 1 - Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install
VITE_API_URL=http://localhost:8000 npm run dev
```

App: http://localhost:5173

### Option 2: Docker Compose

```bash
docker-compose up
```

Access:
- Frontend: http://localhost
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Option 3: Kubernetes

```bash
# Create namespace and deploy
kubectl apply -f k8s/

# Port forward to access
kubectl port-forward -n ani-stream svc/ani-stream-frontend 80:80
kubectl port-forward -n ani-stream svc/ani-stream-api 8000:8000
```

---

## 📁 Project Structure (Production-Grade)

```
ani-stream-ops/
├── backend/                    # Python FastAPI
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # App factory
│   │   ├── config.py          # Settings
│   │   ├── models/            # Pydantic models
│   │   │   ├── __init__.py
│   │   │   ├── anime.py
│   │   │   └── episode.py
│   │   ├── routes/            # API endpoints
│   │   │   ├── __init__.py
│   │   │   ├── anime.py
│   │   │   ├── episodes.py
│   │   │   └── health.py
│   │   ├── services/          # Business logic
│   │   │   ├── __init__.py
│   │   │   └── anime_service.py
│   │   └── utils/             # Utilities
│   │       ├── __init__.py
│   │       └── logger.py
│   ├── tests/                 # Unit tests
│   ├── main.py                # Entry point
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .dockerignore
│   └── README.md
│
├── frontend/                   # React + Vite
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── AnimeCard.jsx
│   │   │   └── AnimeModal.jsx
│   │   └── api/
│   │       └── animeApi.js
│   ├── public/
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── .env.example
│   └── README.md
│
├── k8s/                        # Kubernetes manifests
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml
│   └── configmap.yaml
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml           # GitHub Actions
│
├── docker-compose.yml
├── .env.example
├── .gitignore
├── README.md
└── SETUP.md
```

---

## 🐳 Docker Commands

```bash
# Build images
docker-compose build

# Start services
docker-compose up

# Stop services
docker-compose down

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

---

## ☸️ Kubernetes Commands

```bash
# Deploy
kubectl apply -f k8s/

# View pods
kubectl get pods -n ani-stream

# View services
kubectl get svc -n ani-stream

# View HPA
kubectl get hpa -n ani-stream

# Port forwarding
kubectl port-forward -n ani-stream svc/ani-stream-frontend 80:80
kubectl port-forward -n ani-stream svc/ani-stream-api 8000:8000

# View logs
kubectl logs -n ani-stream -l app=ani-stream-api
kubectl logs -n ani-stream -l app=ani-stream-frontend
```

---

## 📝 Environment Variables

**Backend (.env):**
```
APP_NAME=Ani-Stream-Ops API
DEBUG=False
PORT=8000
HOST=0.0.0.0
ALLOWED_ORIGINS=*
```

**Frontend (.env):**
```
VITE_API_URL=http://localhost:8000
```

---

## 🔄 CI/CD with GitHub Actions

The pipeline includes:
1. Run tests
2. Build Docker images
3. Push to Amazon ECR
4. Deploy to EKS
5. Rollout verification

---

## 📚 API Endpoints

- `GET /health` - Health check
- `GET /api/anime` - All anime
- `GET /api/anime/search?q=query` - Search
- `GET /api/anime/trending/top` - Trending
- `GET /api/anime/{id}` - Single anime
- `GET /api/anime/{id}/episodes` - Episodes

---

## ✨ Production Checklist

- [x] Organized backend structure (models, routes, services)
- [x] Organized frontend structure (components, api, styles)
- [x] Docker multi-stage builds
- [x] Kubernetes manifests with HPA
- [x] Environment configuration
- [x] Health checks
- [x] Logging
- [x] Non-root Docker user
- [x] Resource limits
- [x] Nginx reverse proxy
- [x] Docker Compose for local development
- [x] Complete documentation

---

## 🚀 Deployment

### AWS EKS

```bash
# Create cluster
exsctl create cluster --name ani-stream --region us-east-1

# Create ECR repos
aws ecr create-repository --repository-name ani-stream-api
aws ecr create-repository --repository-name ani-stream-frontend

# Deploy
kubectl apply -f k8s/
```

### Heroku

```bash
heroku create ani-stream-api
heroku container:push web
heroku container:release web
```

---

**Ready for production! 🎌**
