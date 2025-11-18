"""
Location database model definition.

This module defines the SQLAlchemy model for the Location entity.
"""
from datetime import datetime
from typing import Optional, List, Dict, Any
from sqlalchemy import Column, String, Float, Integer, DateTime, JSON, Index
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

from ..core.database import Base

class Location(Base):
    """
    Represents a geographical location with associated metadata.
    """
    __tablename__ = "locations"
    
    # Primary key and basic info
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    slug = Column(String, unique=True, index=True, nullable=False)
    country = Column(String, index=True)
    region = Column(String, index=True)
    
    # Geographical coordinates
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    
    # Location metadata
    timezone = Column(String)
    currency = Column(String(3))  # ISO 4217 currency code
    language = Column(String(5))  # ISO 639-1 language code
    
    # Cost of living data (cached from external APIs)
    cost_of_living = Column(JSONB, default=dict)
    
    # Weather data (cached from external APIs)
    weather_data = Column(JSONB, default=dict)
    
    # Digital nomad specific data
    nomad_score = Column(Float, index=True)
    internet_speed = Column(JSONB, default=dict)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    # reviews = relationship("Review", back_populates="location")
    
    # Indexes
    __table_args__ = (
        Index('idx_location_geo', 'latitude', 'longitude'),
        Index('idx_location_name_country', 'name', 'country'),
    )
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert model instance to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'slug': self.slug,
            'country': self.country,
            'region': self.region,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'timezone': self.timezone,
            'currency': self.currency,
            'language': self.language,
            'nomad_score': self.nomad_score,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }

# TODO: Add more model methods as needed
# TODO: Add validation methods
# TODO: Add methods for calculating derived fields
# TODO: Add support for full-text search
# TODO: Add caching layer for frequently accessed data
