"""
Location-related API endpoints.

This module contains all the route handlers for location-related operations.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from ....core.database import get_db
from ....models.location import Location as DBLocation
from ....models.schemas import (
    Location, LocationCreate, LocationUpdate, 
    LocationList, LocationFilters, CostOfLivingTier
)

router = APIRouter()

@router.get("/", response_model=LocationList)
async def list_locations(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of records to return"),
    filters: LocationFilters = Depends()
) -> LocationList:
    """
    Retrieve a paginated list of locations with optional filtering.
    """
    # TODO: Implement filtering logic
    # TODO: Add sorting options
    # TODO: Add search functionality
    query = db.query(DBLocation)
    
    # Apply filters
    if filters.min_score is not None:
        query = query.filter(DBLocation.nomad_score >= filters.min_score)
    if filters.country:
        query = query.filter(DBLocation.country.ilike(f"%{filters.country}%"))
    
    total = query.count()
    items = query.offset(skip).limit(limit).all()
    
    return LocationList(
        total=total,
        items=items,
        page=skip // limit + 1,
        size=len(items),
        total_pages=(total + limit - 1) // limit
    )

@router.post("/", response_model=Location, status_code=status.HTTP_201_CREATED)
async def create_location(
    location: LocationCreate, 
    db: Session = Depends(get_db)
) -> Location:
    """
    Create a new location.
    """
    # Check if location with same slug already exists
    db_location = db.query(DBLocation).filter(DBLocation.slug == location.slug).first()
    if db_location:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Location with this slug already exists"
        )
    
    # TODO: Add validation for location data
    # TODO: Add geocoding to get coordinates if not provided
    
    # Create new location
    db_location = DBLocation(**location.dict())
    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    
    return db_location

@router.get("/{location_id}", response_model=Location)
async def get_location(
    location_id: int, 
    db: Session = Depends(get_db)
) -> Location:
    """
    Get a specific location by ID.
    """
    db_location = db.query(DBLocation).filter(DBLocation.id == location_id).first()
    if db_location is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )
    return db_location

@router.put("/{location_id}", response_model=Location)
async def update_location(
    location_id: int, 
    location_update: LocationUpdate, 
    db: Session = Depends(get_db)
) -> Location:
    """
    Update an existing location.
    """
    db_location = db.query(DBLocation).filter(DBLocation.id == location_id).first()
    if db_location is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )
    
    # Update fields from the request
    update_data = location_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_location, field, value)
    
    db.commit()
    db.refresh(db_location)
    
    return db_location

@router.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_location(
    location_id: int, 
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a location.
    """
    db_location = db.query(DBLocation).filter(DBLocation.id == location_id).first()
    if db_location is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )
    
    db.delete(db_location)
    db.commit()
    
    # Return 204 No Content on successful deletion
    return None

# TODO: Add more endpoints as needed:
# - Search locations by name/description
# - Get locations near coordinates
# - Get locations by cost of living tier
# - Get locations by weather conditions
# - Get locations by internet speed
# - Get locations by safety score

# TODO: Add caching for frequently accessed endpoints
# TODO: Add rate limiting
# TODO: Add request validation middleware
# TODO: Add response compression
