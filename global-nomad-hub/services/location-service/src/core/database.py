"""
Database configuration and session management for the Location Service.

This module provides database connection, session management, and
initialization utilities.
"""
from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

from .config import settings

# Create database engine
engine = create_engine(
    settings.DATABASE_URI,
    pool_pre_ping=True,  # Enable connection health checks
    pool_size=5,  # Number of connections to keep open in the pool
    max_overflow=10,  # Number of connections to allow in overflow
    pool_timeout=30,  # Seconds to wait before giving up on getting a connection
    pool_recycle=1800,  # Recycle connections after this many seconds
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all models
Base = declarative_base()

def get_db() -> Generator[Session, None, None]:
    """
    Dependency function that yields database sessions.
    
    Yields:
        Session: A database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# TODO: Add database migration utilities
# TODO: Implement connection retry logic
# TODO: Add support for read replicas
# TODO: Implement connection pooling optimizations
# TODO: Add query logging in development mode

# Import models here to ensure they are registered with SQLAlchemy
# This must be done after Base is defined
# from ..models.location import Location  # noqa: F401
