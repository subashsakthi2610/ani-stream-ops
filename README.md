# 🎌 Ani-Stream-Ops

A full-stack anime streaming cloud application built with **React.js**, **Python FastAPI**, **Kubernetes autoscaling**, and a fully automated **GitHub Actions → Amazon ECR → EKS** CI/CD pipeline.

---

## Architecture

```
User Browser
     │
     ▼
[React Frontend]  ──── calls ────►  [Python FastAPI]
     │                                     │
[Nginx container]                   [Anime Catalog API]
     │                               /search /episodes
     └──── both deployed on ──────►  [Kubernetes (EKS)]
                                      HPA auto-scales
                                           │
                               [GitHub Actions CI/CD]
                                Build → ECR → Deploy
```

---

## Tech Stack

| Layer        | Technology                          |
|-------------|--------------------------------------|
| Frontend     | React 18, Vite, CSS                 |
| Backend API  | Python 3.12, FastAPI, Uvicorn       |
| Containers   | Docker (multi-stage builds)         |
| Registry     | Amazon ECR                          |
| Orchestration| Kubernetes (EKS), HPA               |
| CI/CD        | GitHub Actions                      |
| Web Server   | Nginx (frontend)                    |

---

## Project Structure

```
ani-stream-ops/
├── frontend/
│   ├── src/
│   │   ├── App.jsx             # Root component
│   │   ├── App.css             # All styles
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── AnimeCard.jsx
│   │   │   └── AnimeModal.jsx
│   │   └── api/
│   │       └── animeApi.js     # API client
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
├── backend/
│   ├── main.py                 # FastAPI app
│   ├── requirements.txt
│   └── Dockerfile
├── k8s/
│   └── deployment.yaml         # K8s Deployments, Services, HPA
└── .github/
    └── workflows/
        └── ci-cd.yml           # GitHub Actions pipeline
```

---

## Quick Start (Local)

### Backend
```bash
cd backend
pip install -r requirements.txt
python main.py
# API running at http://localhost:8000
# Docs at http://localhost:8000/docs
```

### Frontend
```bash
cd frontend
npm install
VITE_API_URL=http://localhost:8000 npm run dev
# App running at http://localhost:5173
```

---

## API Endpoints

| Method | Endpoint                        | Description              |
|--------|---------------------------------|--------------------------|
| GET    | `/health`                       | Health check             |
| GET    | `/api/anime`                    | All anime (with filters) |
| GET    | `/api/anime/search?q=`          | Search by title          |
| GET    | `/api/anime/trending/top`       | Top rated anime          |
| GET    | `/api/anime/{id}`               | Single anime by ID       |
| GET    | `/api/anime/{id}/episodes`      | Episodes for an anime    |

Visit `http://localhost:8000/docs` for the interactive Swagger UI.

---

## CI/CD Pipeline

Every push to `main` triggers:

```
Push to main
     │
     ▼
[1] Run Tests (pytest + npm build)
     │
     ▼
[2] Build Docker Images
     │
     ▼
[3] Push to Amazon ECR (tagged with commit SHA)
     │
     ▼
[4] kubectl apply → EKS
     │
     ▼
[5] Rollout status check ✅
```

### GitHub Secrets Required

| Secret                 | Description                        |
|------------------------|------------------------------------|
| `AWS_ACCESS_KEY_ID`    | AWS IAM access key                 |
| `AWS_SECRET_ACCESS_KEY`| AWS IAM secret key                 |
| `AWS_ACCOUNT_ID`       | Your 12-digit AWS account ID       |
| `EKS_CLUSTER_NAME`     | Name of your EKS cluster           |
| `API_URL`              | Public URL of deployed API         |

---

## Kubernetes Autoscaling (HPA)

| Deployment    | Min Pods | Max Pods | CPU Trigger | Memory Trigger |
|--------------|---------|---------|-------------|----------------|
| ani-api      | 2       | 10      | 70%         | 80%            |
| ani-frontend | 2       | 6       | 70%         | —              |

```bash
# Watch HPA in action
kubectl get hpa -n ani-stream -w
```

---

## Resume Bullet Points

> *"Developed full-stack anime streaming app with React.js frontend and Python FastAPI backend; automated CI/CD via GitHub Actions to build, push Docker images to Amazon ECR, and deploy to Kubernetes with HPA auto-scaling (2–10 pods)."*

---

## Setup on AWS EKS

```bash
# 1. Create EKS cluster
eksctl create cluster --name ani-stream --region us-east-1 --nodes 2

# 2. Create ECR repos
aws ecr create-repository --repository-name ani-stream-api
aws ecr create-repository --repository-name ani-stream-frontend

# 3. Push your code to GitHub — pipeline runs automatically!
```
