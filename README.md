# EvalAssistAI

EvalAssistAI is project SW-032: an AI-based automated evaluation system for subjective/descriptive answer sheets.

This repository currently contains only the Milestone 1 foundation. It does not implement OCR, AI evaluation, authentication, assessments, question management, uploads, dashboards, or analytics yet.

## Architecture

EvalAssistAI uses a simple modular monolith architecture with clearly separated frontend and backend folders.

## Approved technology stack

- Frontend: React + Vite
- Backend: Python + FastAPI
- Database: PostgreSQL
- OCR: external handwriting OCR service (future milestone)
- AI: LLM API (future milestone)

## Project structure

```text
backend/   FastAPI application and backend tests
frontend/  React + Vite application
```

## Environment variables

Copy `.env.example` to `.env` for backend local development and set safe local values:

```bash
cp .env.example .env
```

Required backend variables:

- `DATABASE_URL`: PostgreSQL connection URL, for example `postgresql+psycopg://user:password@localhost:5432/evalassistai`
- `FRONTEND_ORIGIN`: allowed frontend origin, usually `http://localhost:5173`

Frontend variable:

- `VITE_API_BASE_URL`: backend URL, usually `http://localhost:8000`

Do not commit `.env` or real secrets.

## Run the backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend health endpoint:

```bash
curl http://localhost:8000/health
```

Database connectivity endpoint:

```bash
curl http://localhost:8000/health/db
```

The `/health/db` endpoint requires PostgreSQL to be running and `DATABASE_URL` to point to a reachable database.

## Run the frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` to view the foundation page and backend connection status.

## Tests and checks

Backend tests:

```bash
cd backend
pytest
```

Frontend build:

```bash
cd frontend
npm install
npm run build
```
