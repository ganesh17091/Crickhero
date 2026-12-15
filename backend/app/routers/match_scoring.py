from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Match, MatchBall, Team, Player
from app.security import get_current_user
from pydantic import BaseModel
from uuid import UUID, uuid4
import uuid

# Create router
router = APIRouter()

# Pydantic models for data validation
class MatchBallBase(BaseModel):
    match_id: str
    ball_number: int  # Ball number in the innings
    over_number: int  # Over number in the innings
    batsman_id: str
    bowler_id: str
    runs_scored: int
    is_wicket: bool = False
    wicket_type: str = None  # Bowled, LBW, Caught, etc.
    is_extra: bool = False
    extra_type: str = None  # Wide, No Ball, Bye, Leg Bye
    extra_runs: int = 0
    is_boundary: bool = False
    boundary_type: str = None  # 4 or 6

class MatchBallCreate(MatchBallBase):
    pass

class MatchBallUpdate(MatchBallBase):
    pass

class MatchBallResponse(MatchBallBase):
    id: str
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True

# Match ball scoring endpoints
@router.post("/", response_model=MatchBallResponse, status_code=status.HTTP_201_CREATED)
async def create_match_ball(
    match_ball: MatchBallCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Record a ball in match scoring"""

    # Validate match exists
    match = db.query(Match).filter(Match.id == match_ball.match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Match not found"
        )

    # Validate players exist
    batsman = db.query(Player).filter(Player.id == match_ball.batsman_id).first()
    bowler = db.query(Player).filter(Player.id == match_ball.bowler_id).first()

    if not batsman or not bowler:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Batsman or bowler not found"
        )

    # Validate ball number
    if match_ball.ball_number <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ball number must be positive"
        )

    # Validate over number
    if match_ball.over_number <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Over number must be positive"
        )

    # Create new ball record
    db_match_ball = MatchBall(
        id=str(uuid4()),
        match_id=match_ball.match_id,
        ball_number=match_ball.ball_number,
        over_number=match_ball.over_number,
        batsman_id=match_ball.batsman_id,
        bowler_id=match_ball.bowler_id,
        runs_scored=match_ball.runs_scored,
        is_wicket=match_ball.is_wicket,
        wicket_type=match_ball.wicket_type,
        is_extra=match_ball.is_extra,
        extra_type=match_ball.extra_type,
        extra_runs=match_ball.extra_runs,
        is_boundary=match_ball.is_boundary,
        boundary_type=match_ball.boundary_type
    )

    db.add(db_match_ball)
    db.commit()
    db.refresh(db_match_ball)

    return db_match_ball

@router.get("/", response_model=List[MatchBallResponse])
async def get_match_balls(
    match_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all balls for a specific match with pagination"""
    match_balls = db.query(MatchBall).filter(MatchBall.match_id == match_id).offset(skip).limit(limit).all()
    return match_balls

@router.get("/{ball_id}", response_model=MatchBallResponse)
async def get_match_ball(
    ball_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific ball by ID"""
    match_ball = db.query(MatchBall).filter(MatchBall.id == ball_id).first()
    if not match_ball:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match ball not found"
        )
    return match_ball

@router.put("/{ball_id}", response_model=MatchBallResponse)
async def update_match_ball(
    ball_id: str,
    match_ball_update: MatchBallUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a match ball record"""
    db_match_ball = db.query(MatchBall).filter(MatchBall.id == ball_id).first()
    if not db_match_ball:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match ball not found"
        )

    # Update fields
    for key, value in match_ball_update.dict(exclude_unset=True).items():
        setattr(db_match_ball, key, value)

    db.commit()
    db.refresh(db_match_ball)

    return db_match_ball

@router.delete("/{ball_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_match_ball(
    ball_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a match ball record"""
    match_ball = db.query(MatchBall).filter(MatchBall.id == ball_id).first()
    if not match_ball:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match ball not found"
        )

    db.delete(match_ball)
    db.commit()

    return None

# Additional endpoints for match scoring operations
@router.get("/match/{match_id}/scorecard", response_model=dict)
async def get_match_scorecard(
    match_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get complete scorecard for a match"""

    # Get match details
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )

    # Get all balls for the match
    match_balls = db.query(MatchBall).filter(MatchBall.match_id == match_id).order_by(MatchBall.over_number, MatchBall.ball_number).all()

    # Group balls by innings (simplified for now)
    innings1_balls = [ball for ball in match_balls if ball.over_number <= 20]  # Assuming T20 format
    innings2_balls = [ball for ball in match_balls if ball.over_number > 20]

    # Calculate scores
    innings1_score = sum(ball.runs_scored + ball.extra_runs for ball in innings1_balls)
    innings1_wickets = len([ball for ball in innings1_balls if ball.is_wicket])

    innings2_score = sum(ball.runs_scored + ball.extra_runs for ball in innings2_balls)
    innings2_wickets = len([ball for ball in innings2_balls if ball.is_wicket])

    # Get team names
    team1 = db.query(Team).filter(Team.id == match.team1_id).first()
    team2 = db.query(Team).filter(Team.id == match.team2_id).first()

    return {
        "match_id": match.id,
        "team1_name": team1.name if team1 else None,
        "team2_name": team2.name if team2 else None,
        "innings1_score": innings1_score,
        "innings1_wickets": innings1_wickets,
        "innings2_score": innings2_score,
        "innings2_wickets": innings2_wickets,
        "total_balls": len(match_balls),
        "balls": match_balls
    }