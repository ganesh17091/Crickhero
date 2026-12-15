from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Tournament, Team
from app.security import get_current_user
from pydantic import BaseModel
from uuid import UUID
import uuid

# Create router
router = APIRouter()

# Pydantic models for data validation
class TournamentBase(BaseModel):
    name: str
    description: str = None
    start_date: str
    end_date: str
    format: str  # League, Knockout, Round-Robin, Hybrid
    status: str  # Scheduled, Ongoing, Completed, Cancelled

class TournamentCreate(TournamentBase):
    pass

class TournamentUpdate(TournamentBase):
    pass

class TournamentResponse(TournamentBase):
    id: str
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True

# Tournament endpoints
@router.post("/", response_model=TournamentResponse, status_code=status.HTTP_201_CREATED)
async def create_tournament(
    tournament: TournamentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new tournament"""

    # Validate tournament format
    valid_formats = ["League", "Knockout", "Round-Robin", "Hybrid"]
    if tournament.format not in valid_formats:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid tournament format. Must be one of: League, Knockout, Round-Robin, Hybrid"
        )

    # Validate tournament status
    valid_status = ["Scheduled", "Ongoing", "Completed", "Cancelled"]
    if tournament.status not in valid_status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid tournament status. Must be one of: Scheduled, Ongoing, Completed, Cancelled"
        )

    # Create new tournament
    db_tournament = Tournament(
        id=str(uuid.uuid4()),
        name=tournament.name,
        description=tournament.description,
        start_date=tournament.start_date,
        end_date=tournament.end_date,
        format=tournament.format,
        status=tournament.status
    )

    db.add(db_tournament)
    db.commit()
    db.refresh(db_tournament)

    return db_tournament

@router.get("/", response_model=List[TournamentResponse])
async def get_tournaments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all tournaments with pagination"""
    tournaments = db.query(Tournament).offset(skip).limit(limit).all()
    return tournaments

@router.get("/{tournament_id}", response_model=TournamentResponse)
async def get_tournament(
    tournament_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific tournament by ID"""
    tournament = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not tournament:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tournament not found"
        )
    return tournament

@router.put("/{tournament_id}", response_model=TournamentResponse)
async def update_tournament(
    tournament_id: str,
    tournament_update: TournamentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a tournament"""
    db_tournament = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not db_tournament:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tournament not found"
        )

    # Validate tournament format (if being updated)
    if tournament_update.format:
        valid_formats = ["League", "Knockout", "Round-Robin", "Hybrid"]
        if tournament_update.format not in valid_formats:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid tournament format. Must be one of: League, Knockout, Round-Robin, Hybrid"
            )

    # Validate tournament status (if being updated)
    if tournament_update.status:
        valid_status = ["Scheduled", "Ongoing", "Completed", "Cancelled"]
        if tournament_update.status not in valid_status:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid tournament status. Must be one of: Scheduled, Ongoing, Completed, Cancelled"
            )

    # Update tournament fields
    for key, value in tournament_update.dict(exclude_unset=True).items():
        setattr(db_tournament, key, value)

    db.commit()
    db.refresh(db_tournament)

    return db_tournament

@router.delete("/{tournament_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_tournament(
    tournament_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a tournament"""
    tournament = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not tournament:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tournament not found"
        )

    db.delete(tournament)
    db.commit()

    return None