"""
Pydantic schemas for request/response validation.

This module defines the data validation schemas used for API requests and responses.
"""
from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, HttpUrl, validator
from enum import Enum

# Enums for validation
class CostOfLivingTier(str, Enum):
    VERY_LOW = "very_low"
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    VERY_HIGH = "very_high"

class InternetSpeedTier(str, Enum):
    POOR = "poor"  # < 10 Mbps
    FAIR = "fair"  # 10-30 Mbps
    GOOD = "good"  # 30-100 Mbps
    EXCELLENT = "excellent"  # > 100 Mbps

# Base schemas
class LocationBase(BaseModel):
    """Base schema for location data."""
    name: str = Field(..., min_length=2, max_length=100, example="Bangkok")
    slug: str = Field(..., min_length=2, max_length=100, example="bangkok-thailand")
    country: str = Field(..., min_length=2, max_length=100, example="Thailand")
    region: Optional[str] = Field(None, max_length=100, example="Central Thailand")
    latitude: float = Field(..., ge=-90, le=90, example=13.7563)
    longitude: float = Field(..., ge=-180, le=180, example=100.5018)
    timezone: Optional[str] = Field(None, example="Asia/Bangkok")
    currency: Optional[str] = Field(None, min_length=3, max_length=3, example="THB")
    language: Optional[str] = Field(None, min_length=2, max_length=5, example="th")

# Request schemas
class LocationCreate(LocationBase):
    """Schema for creating a new location."""
    pass

class LocationUpdate(BaseModel):
    """Schema for updating an existing location."""
    name: Optional[str] = Field(None, min_length=2, max_length=100, example="Bangkok")
    country: Optional[str] = Field(None, min_length=2, max_length=100, example="Thailand")
    # Add other updatable fields as needed

# Response schemas
class Location(LocationBase):
    """Schema for location response data."""
    id: int
    nomad_score: Optional[float] = Field(None, ge=0, le=100, example=85.5)
    cost_of_living: Optional[Dict[str, Any]] = Field(None, example={"tier": "low", "usd_per_month": 1200})
    internet_speed: Optional[Dict[str, Any]] = Field(None, example={"download_speed": 45.2, "upload_speed": 20.1, "tier": "good"})
    created_at: datetime
    updated_at: datetime
    
    class Config:
        orm_mode = True

class LocationList(BaseModel):
    """Schema for paginated list of locations."""
    total: int
    items: List[Location]
    page: int
    size: int
    total_pages: int

# Search and filter schemas
class LocationFilters(BaseModel):
    """Schema for location filtering options."""
    min_score: Optional[float] = Field(None, ge=0, le=100, example=70.0)
    max_cost: Optional[float] = Field(None, gt=0, example=2000.0)
    country: Optional[str] = None
    region: Optional[str] = None
    has_coworking: Optional[bool] = None
    has_visa: Optional[bool] = None

# TODO: Add more specific validation methods
# TODO: Add example values for all fields
# TODO: Add custom validators for complex fields
# TODO: Add schema for search results with relevance scores
