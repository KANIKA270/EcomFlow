from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

if not settings.DATABASE_URL:
    raise ValueError(
        "DATABASE_URL is missing. Configure it before connecting."
    )

database_url = make_url(settings.DATABASE_URL)

if database_url.drivername in (
    "postgresql", "postgres", "postgresql+psycopg"
):
    database_url = database_url.set(
        drivername="postgresql+psycopg2"
    )

engine = create_engine(
    database_url,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
