from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Venue
from app.security import get_current_user
from pydantic import BaseModel
from uuid import UUID
import uuid

# Create router
router = APIRouter()

# Pydantic models for data validation
class VenueBase(BaseModel):
    name: str
    city: str
    country: str
    capacity: int = None

class VenueCreate(VenueBase):
    pass

class VenueUpdate(VenueBase):
    pass

class VenueResponse(VenueBase):
    id: str
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True

# Venue endpoints
@router.post("/", response_model=VenueResponse, status_code=status.HTTP_201_CREATED)
async def create_venue(
    venue: VenueCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new venue"""

    # Create new venue
    db_venue = Venue(
        id=str(uuid.uuid4()),
        name=venue.name,
        city=venue.city,
        country=venue.country,
        capacity=venue.capacity
    )

    db.add(db_venue)
    db.commit()
    db.refresh(db_venue)

    return db_venue

@router.get("/", response_model=List[VenueResponse])
async def get_venues(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all venues with pagination"""
    venues = db.query(Venue).offset(skip).limit(limit).all()
    return venues

@router.get("/{venue_id}", response_model=VenueResponse)
async def get_venue(
    venue_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific venue by ID"""
    venue = db.query(Venue).filter(Venue.id == venue_id).first()
    if not venue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venue not found"
        )
    return venue

@router.put("/{venue_id}", response_model=VenueResponse)
async def update_venue(
    venue_id: str,
    venue_update: VenueUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a venue"""
    db_venue = db.query(Venue).filter(Venue.id == venue_id).first()
    if not db_venue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venue not found"
        )

    # Update venue fields
    for key, value in venue_update.dict(exclude_unset=True).items():
        setattr(db_venue, key, value)

    db.commit()
    db.refresh(db_venue)

    return db_venue

@router.delete("/{venue_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_venue(
    venue_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a venue"""
    venue = db.query(Venue).filter(Venue.id == venue_id).first()
    if not venue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venue not found"
        )

    db.delete(venue)
    db.commit()

    return None