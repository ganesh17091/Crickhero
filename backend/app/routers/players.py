from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Player, Team
from app.security import get_current_user
from pydantic import BaseModel
from uuid import UUID
import uuid

# Create router
router = APIRouter()

# Pydantic models for data validation
class PlayerBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: str
    role: str
    team_id: str

class PlayerCreate(PlayerBase):
    pass

class PlayerUpdate(PlayerBase):
    pass

class PlayerResponse(PlayerBase):
    id: str
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True

# Player endpoints
@router.post("/", response_model=PlayerResponse, status_code=status.HTTP_201_CREATED)
async def create_player(
    player: PlayerCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new player"""

    # Check if team exists
    team = db.query(Team).filter(Team.id == player.team_id).first()
    if not team:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Team not found"
        )

    # Create new player
    db_player = Player(
        id=str(uuid.uuid4()),
        first_name=player.first_name,
        last_name=player.last_name,
        date_of_birth=player.date_of_birth,
        role=player.role,
        team_id=player.team_id
    )

    db.add(db_player)
    db.commit()
    db.refresh(db_player)

    return db_player

@router.get("/", response_model=List[PlayerResponse])
async def get_players(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all players with pagination"""
    players = db.query(Player).offset(skip).limit(limit).all()
    return players

@router.get("/{player_id}", response_model=PlayerResponse)
async def get_player(
    player_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific player by ID"""
    player = db.query(Player).filter(Player.id == player_id).first()
    if not player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Player not found"
        )
    return player

@router.put("/{player_id}", response_model=PlayerResponse)
async def update_player(
    player_id: str,
    player_update: PlayerUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a player"""
    db_player = db.query(Player).filter(Player.id == player_id).first()
    if not db_player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Player not found"
        )

    # Check if team exists (if team_id is being updated)
    if player_update.team_id and player_update.team_id != db_player.team_id:
        team = db.query(Team).filter(Team.id == player_update.team_id).first()
        if not team:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Team not found"
            )

    # Update player fields
    for key, value in player_update.dict(exclude_unset=True).items():
        setattr(db_player, key, value)

    db.commit()
    db.refresh(db_player)

    return db_player

@router.delete("/{player_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_player(
    player_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a player"""
    player = db.query(Player).filter(Player.id == player_id).first()
    if not player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Player not found"
        )

    db.delete(player)
    db.commit()

    return None