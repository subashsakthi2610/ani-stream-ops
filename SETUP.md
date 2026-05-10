# 🎌 Ani-Stream-Ops Setup Guide

## Quick Start (5 minutes)

### Prerequisites
- **Python 3.12+**
- **Node.js 20+** & npm

### Terminal 1 - Backend

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start FastAPI backend
python main.py
```

**Expected Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

✅ Backend is running at `http://localhost:8000`

---

### Terminal 2 - Frontend

```bash
# Install Node dependencies
npm install

# Start React development server
NVITE_API_URL=http://localhost:8000 npm run dev
```

**Expected Output:**
```
  VITE v5.x.x  ready in 1234 ms

  ➜  Local:   http://localhost:5173/
```

✅ Frontend is running at `http://localhost:5173`

---

## 🌐 Access the App

Open your browser:
```
http://localhost:5173
```

### Features to Test:
- ✅ Browse anime grid
- ✅ Search by title (debounced)
- ✅ Filter by status (ongoing/completed)
- ✅ View trending/top-rated anime
- ✅ Click anime cards to see details
- ✅ View episodes in modal

---

## 🔗 API Endpoints

Backend runs at: `http://localhost:8000`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/api/anime` | Get all anime |
| GET | `/api/anime?genre=Action` | Filter by genre |
| GET | `/api/anime?status=ongoing` | Filter by status |
| GET | `/api/anime/search?q=naruto` | Search anime |
| GET | `/api/anime/trending/top` | Get top-rated anime |
| GET | `/api/anime/{id}` | Get single anime |
| GET | `/api/anime/{id}/episodes` | Get episodes |

### Interactive Docs:
Visit `http://localhost:8000/docs` for Swagger UI

---

## 📁 Project Structure

```
ani-stream-ops/
├── src/                    # Frontend source
│   ├── main.jsx           # React entry point
│   ├── App.jsx            # Root component
│   ├── App.css            # All styling
│   ├── components/        # React components
│   │   ├── Navbar.jsx
│   │   ├── AnimeCard.jsx
│   │   └── AnimeModal.jsx
│   └── api/
│       └── animeApi.js    # API client
├── package.json           # npm dependencies
├── vite.config.js         # Vite configuration
├── index.html             # HTML entry point
├── main.py                # FastAPI backend
├── requirements.txt       # Python dependencies
├── .env.example           # Environment template
├── .gitignore             # Git ignore rules
└── venv/                  # Virtual environment (created by you)
```

---

## 🐳 Docker Deployment

### Build Images

```bash
# Frontend
docker build -f Dockerfile -t ani-stream-frontend:latest .

# Backend
docker build -f mnt/user-data/outputs/ani-stream-ops/backend/Dockerfile -t ani-stream-api:latest .
```

### Run with Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'
services:
  backend:
    image: ani-stream-api:latest
    ports:
      - "8000:8000"
    environment:
      - PORT=8000

  frontend:
    image: ani-stream-frontend:latest
    ports:
      - "80:80"
    environment:
      - VITE_API_URL=http://localhost:8000
    depends_on:
      - backend
```

Run:
```bash
docker-compose up
```

---

## ☸️ Kubernetes Deployment

```bash
# Apply deployment
kubectl apply -f deployment.yaml

# Watch HPA
kubectl get hpa -n ani-stream -w

# View pods
kubectl get pods -n ani-stream
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000

# Kill process
kill -9 <PID>
```

### CORS Errors
Backend allows all origins. For production, update `main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Restrict here
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Module Not Found
```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### npm Dependencies Issue
```bash
# Clear npm cache
npm cache clean --force

# Remove node_modules
rm -rf node_modules package-lock.json

# Reinstall
npm install
```

---

## 📦 npm Scripts

```bash
npm run dev      # Start dev server (port 5173)
npm run build    # Build for production
npm run preview  # Preview production build
```

---

## 🚀 Production Deployment

### Frontend (Netlify/Vercel)
```bash
npm run build
# Upload `dist/` folder
```

### Backend (AWS/Heroku)
```bash
# Set environment variables
export PORT=8000
export DEBUG=False

# Deploy
python main.py
```

---

## 📝 Environment Variables

Copy `.env.example` to `.env` and customize:

```bash
cp .env.example .env
```

Edit as needed:
- `VITE_API_URL` - Backend URL
- `PORT` - Backend port
- `DEBUG` - Debug mode

---

## 📞 Support

For issues, check:
1. Terminal output for error messages
2. Browser console (F12)
3. Backend logs at `http://localhost:8000/docs`

---

## ✨ Features

✅ Full-stack anime streaming app  
✅ React 18 + Vite (fast HMR)  
✅ Python FastAPI backend  
✅ Mock database (6 anime + episodes)  
✅ Search & filter functionality  
✅ Modal detail views  
✅ Responsive design  
✅ Docker-ready  
✅ Kubernetes-ready  
✅ GitHub Actions CI/CD  

---

**Happy streaming! 🎌**
