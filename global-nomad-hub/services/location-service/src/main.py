"""
Location Service Main Module

This is the entry point for the Location Service.
It initializes the FastAPI application and includes all the API routes.
"""
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import configurations and utilities
from .core.config import settings
from .core.database import engine, Base

# Import API routers
from .api.routes.locations import router as locations_router

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="Location Service",
    description="API for managing location data",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],  # TODO: Restrict to specific methods in production
    allow_headers=["*"],  # TODO: Restrict to specific headers in production
)

# Include API routers
app.include_router(
    locations_router,
    prefix="/api/v1/locations",
    tags=["locations"]
)

# Database initialization
@app.on_event("startup")
async def startup():
    """Initialize database and other services on startup."""
    # TODO: Initialize database connection
    # TODO: Run database migrations
    logger.info("Location Service starting up...")

@app.on_event("shutdown")
async def shutdown():
    """Clean up resources on shutdown."""
    # TODO: Close database connections
    logger.info("Location Service shutting down...")

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    # TODO: Add more comprehensive health checks
    return {"status": "healthy"}

# TODO: Add more endpoints and functionality as needed
# TODO: Implement proper error handling
# TODO: Add request/response logging middleware
# TODO: Add metrics collection
# TODO: Add request ID tracking