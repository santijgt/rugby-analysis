# Rugby match analysis

## Description
Rugby Analysis is a web app that analyses recorded rugby matches and turns them into statistics. A coach uploads the video of a match and gets a PDF report with position-based stats: territory per team, heat maps, distance covered, team shape and time spent in each zone of the pitch.

It is aimed at amateur and youth clubs, which record their matches but rarely have an analyst or the budget for professional tools. The analysis is automatic (no manual tagging) and works with footage from a fixed camera on the halfway line or a camera that follows the play. Television broadcasts are out of scope.

Everything runs locally in Docker, so the videos never leave the club's computer. The app is started with a one-click launcher that always downloads the latest version from GitHub.

**Status:** version `0.1.0` is the app skeleton (three screens, the backend connection, the Docker images and the launcher). The video analysis is still in the experiments stage (`experimenting/`) and moves into the backend from January 2027.

### Stack
- **Frontend:** React + TypeScript, built with Vite; React Router; CSS Modules with a shared theme.
- **Backend:** FastAPI (Python 3.13), tested with pytest.
- **Analysis (planned):** OpenCV, a player detector and multi-object tracking, homography to map players onto the pitch.
- **Storage and report (planned):** SQLite with SQLAlchemy; matplotlib + WeasyPrint for the PDF.
- **Deployment:** Docker Compose, with nginx serving the app and forwarding `/api` to the backend; GitHub Actions runs the checks and publishes the images to ghcr.io.

The reasons behind each choice and the folder structure are explained in [ARQUITECTURA.md](docs/ARQUITECTURA.md) (Spanish).

## How to use it
1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/), open it and wait until it's running.
2. Download the `deploy/` folder (it contains `docker-compose.yml`, `Iniciar.bat` and `Detener.bat`).
3. Double-click `Iniciar.bat`. It downloads the latest version and opens the app at `http://localhost:8080`.
4. Double-click `Detener.bat` to stop it. Uploaded data is kept for the next start.

To use a different port, create a `.env` file in the `deploy/` folder with a line such as `FRONTEND_PORT=8081`.

## Development

### Requirements
Git, Docker Desktop, Node.js 22 and Python 3.13.

### Get the code
```
git clone https://github.com/santijgt/rugby-analysis.git
cd rugby-analysis
```

### Option 1: run everything in Docker
From the repo root, with Docker Desktop running:
```
docker compose up --build
```
The app opens at `http://localhost:8080`. Stop it with `Ctrl+C`, then `docker compose down`.

### Option 2: run without Docker (live reload)
Backend, in a first terminal (from the repo root):
```
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
fastapi dev src/rugby_analysis/main.py
```
The API runs at `http://localhost:8000`, with its docs at `http://localhost:8000/api/docs`.

Frontend, in a second terminal (from the repo root):
```
cd frontend
npm ci
npm run dev
```
The app opens at `http://localhost:5173`. Requests to `/api` are forwarded to the backend on port 8000.

### Checks before committing
Backend (in `backend/`, with its venv active):
```
pytest
```
Frontend (in `frontend/`):
```
npm run lint
npm run format:check
npm run build
```

### Publishing
Every push to `main` triggers GitHub Actions, which builds both Docker images and publishes them on ghcr.io (`ghcr.io/santijgt/rugby-analysis-backend` and `-frontend`). `Iniciar.bat` always downloads the latest ones.

## Experiments (Phase 1)
The early OpenCV and YOLO experiments live in `experimenting/` and use their own virtual environment, created in the repo root:
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r experimenting/requirements.txt
```
Run the scripts from the repo root, for example:
```
python experimenting/02_yolo/yolo_01.py
```

## Progress log
Go to [LOG.md](docs/LOG.md)
