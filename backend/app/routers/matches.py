from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Match, Team, Tournament, Venue
from app.security import get_current_user
from pydantic import BaseModel
from uuid import UUID
import uuid

# Create router
router = APIRouter()

# Pydantic models for data validation
class MatchBase(BaseModel):
    tournament_id: str = None
    team1_id: str
    team2_id: str
    venue_id: str
    match_date: str
    match_format: str  # Test, ODI, T20
    overs: int
    toss_winner_team_id: str = None
    toss_decision: str = None  # Bat, Field
    status: str  # Scheduled, In Progress, Completed, Cancelled

class MatchCreate(MatchBase):
    pass

class MatchUpdate(MatchBase):
    pass

class MatchResponse(MatchBase):
    id: str
    team1_score: int = None
    team1_wickets: int = None
    team1_overs_batted: float = None
    team2_score: int = None
    team2_wickets: int = None
    team2_overs_batted: float = None
    winner_team_id: str = None
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True

# Match endpoints
@router.post("/", response_model=MatchResponse, status_code=status.HTTP_201_CREATED)
async def create_match(
    match: MatchCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new match"""

    # Validate match format
    valid_formats = ["Test", "ODI", "T20"]
    if match.match_format not in valid_formats:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid match format. Must be one of: Test, ODI, T20"
        )

    # Validate match status
    valid_status = ["Scheduled", "In Progress", "Completed", "Cancelled"]
    if match.status not in valid_status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid match status. Must be one of: Scheduled, In Progress, Completed, Cancelled"
        )

    # Check if teams exist
    team1 = db.query(Team).filter(Team.id == match.team1_id).first()
    team2 = db.query(Team).filter(Team.id == match.team2_id).first()
    if not team1 or not team2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="One or both teams not found"
        )

    # Check if venue exists
    venue = db.query(Venue).filter(Venue.id == match.venue_id).first()
    if not venue:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Venue not found"
        )

    # Check if tournament exists (if provided)
    if match.tournament_id:
        tournament = db.query(Tournament).filter(Tournament.id == match.tournament_id).first()
        if not tournament:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Tournament not found"
            )

    # Create new match
    db_match = Match(
        id=str(uuid.uuid4()),
        tournament_id=match.tournament_id,
        team1_id=match.team1_id,
        team2_id=match.team2_id,
        venue_id=match.venue_id,
        match_date=match.match_date,
        match_format=match.match_format,
        overs=match.overs,
        toss_winner_team_id=match.toss_winner_team_id,
        toss_decision=match.toss_decision,
        status=match.status
    )

    db.add(db_match)
    db.commit()
    db.refresh(db_match)

    return db_match

@router.get("/", response_model=List[MatchResponse])
async def get_matches(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all matches with pagination"""
    matches = db.query(Match).offset(skip).limit(limit).all()
    return matches

@router.get("/{match_id}", response_model=MatchResponse)
async def get_match(
    match_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific match by ID"""
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )
    return match

@router.put("/{match_id}", response_model=MatchResponse)
async def update_match(
    match_id: str,
    match_update: MatchUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a match"""
    db_match = db.query(Match).filter(Match.id == match_id).first()
    if not db_match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )

    # Validate match format (if being updated)
    if match_update.match_format:
        valid_formats = ["Test", "ODI", "T20"]
        if match_update.match_format not in valid_formats:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid match format. Must be one of: Test, ODI, T20"
            )

    # Validate match status (if being updated)
    if match_update.status:
        valid_status = ["Scheduled", "In Progress", "Completed", "Cancelled"]
        if match_update.status not in valid_status:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid match status. Must be one of: Scheduled, In Progress, Completed, Cancelled"
            )

    # Update match fields
    for key, value in match_update.dict(exclude_unset=True).items():
        setattr(db_match, key, value)

    db.commit()
    db.refresh(db_match)

    return db_match

@router.delete("/{match_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_match(
    match_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a match"""
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )

    db.delete(match)
    db.commit()

    return None