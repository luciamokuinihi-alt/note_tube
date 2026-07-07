# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./notetube.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def init_db():
    """Create all tables. Called once on app startup."""
    Base.metadata.create_all(bind=engine)


def get_db():
    """
    Give each request its own database session, and always close it
    afterward — even if the request fails. Every route that touches
    the database will import this.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
