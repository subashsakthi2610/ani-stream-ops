# Ani-Stream-Ops

> Full-stack anime streaming platform with React, FastAPI, Kubernetes, and automated CI/CD

## 🚀 Quick Start

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

# Frontend (new terminal)
cd frontend
npm install
VITE_API_URL=http://localhost:8000 npm run dev
```

Open: `http://localhost:5173`

## 📁 Project Structure

```
ani-stream-ops/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI app
│   │   ├── config.py               # Configuration
│   │   ├── models/                 # Pydantic models
│   │   ├── routes/                 # API endpoints
│   │   ├── services/               # Business logic
│   │   └── utils/
│   ├── tests/                      # Unit tests
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .dockerignore
│   └── main.py                     # Entry point
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx                # Entry point
│   │   ├── App.jsx                 # Root component
│   │   ├── App.css
│   │   ├── components/             # Reusable components
│   │   ├── pages/                  # Page components
│   │   ├── hooks/                  # Custom hooks
│   │   ├── api/                    # API client
│   │   ├── store/                  # State management
│   │   ├── utils/                  # Utilities
│   │   ├── styles/                 # Global styles
│   │   └── config/                 # Frontend config
│   ├── public/                     # Static assets
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   ├── Dockerfile
│   ├── nginx.conf
│   └── .env.example
│
├── k8s/
│   ├── namespace.yaml
│   ├── deployment.yaml             # K8s deployments
│   ├── service.yaml                # Services
│   ├── ingress.yaml                # Ingress config
│   ├── hpa.yaml                    # Auto-scaling
│   └── configmap.yaml
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml               # GitHub Actions
│
├── docker-compose.yml
├── .env.example
├── .gitignore
├── README.md
└── SETUP.md
```

## 📚 Documentation

See [SETUP.md](./SETUP.md) for detailed setup instructions.

## 🛠 Tech Stack

- **Frontend:** React 18, Vite, TailwindCSS
- **Backend:** Python 3.12, FastAPI, Uvicorn
- **Database:** Mock (easily switch to PostgreSQL)
- **DevOps:** Docker, Kubernetes, GitHub Actions
- **Cloud:** AWS (ECR, EKS)

## 📝 License

MIT
