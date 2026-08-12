import os

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.engine import Engine

from .config import Settings, get_settings
from .database import check_database_connection, create_database_engine

app = FastAPI(title="EvalAssistAI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)


def get_database_engine(settings: Settings = Depends(get_settings)) -> Engine:
    return create_database_engine(settings)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "EvalAssistAI backend"}


@app.get("/health/db")
def database_health(engine: Engine = Depends(get_database_engine)) -> dict[str, str]:
    check_database_connection(engine)
    return {"status": "ok", "database": "connected"}
