from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from .config import Settings


def create_database_engine(settings: Settings) -> Engine:
    """Create a SQLAlchemy engine using the configured PostgreSQL URL."""

    return create_engine(settings.database_url, pool_pre_ping=True)


def check_database_connection(engine: Engine) -> bool:
    """Verify that the database accepts a simple query."""

    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return True
