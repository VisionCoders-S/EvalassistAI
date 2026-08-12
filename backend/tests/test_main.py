from fastapi.testclient import TestClient

from app.config import Settings
from app.database import check_database_connection
from app.main import app


def test_health_endpoint_returns_ok():
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_settings_accept_database_url():
    settings = Settings(database_url="postgresql+psycopg://user:password@localhost:5432/evalassistai")

    assert settings.database_url.startswith("postgresql+psycopg://")


def test_database_connection_checker_uses_engine():
    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, traceback):
            return False

        def execute(self, statement):
            self.statement = statement

    class FakeEngine:
        def __init__(self):
            self.connection = FakeConnection()

        def connect(self):
            return self.connection

    assert check_database_connection(FakeEngine()) is True
