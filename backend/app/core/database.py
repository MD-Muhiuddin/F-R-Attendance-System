from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    # Explicit error for your Linux Mint terminal logs
    raise ValueError("CRITICAL: DATABASE_URL is not set in the environment or .env file.")


engine = create_engine(
    DATABASE_URL,
    pool_size=10,        # Keeps 10 connections ready
    max_overflow=20,     # Allows up to 20 extra connections during peak attendance hours
    pool_pre_ping=True   # Automatically reconnects if the DB restarts (very useful for Docker)
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()