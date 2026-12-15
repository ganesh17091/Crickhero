from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Match, Team, Tournament, PointsTableEntry, TournamentStandings
from app.security import get_current_user
from pydantic import BaseModel
from uuid import uuid4
import uuid

# Create router
router = APIRouter()

# Pydantic models for data validation
class PointsTableEntryBase(BaseModel):
    tournament_id: str
    team_id: str
    position: int
    matches_played: int
    matches_won: int
    matches_lost: int
    matches_tied: int
    matches_no_result: int
    points: int
    net_run_rate: float

class PointsTableEntryCreate(PointsTableEntryBase):
    pass

class PointsTableEntryUpdate(PointsTableEntryBase):
    pass

class PointsTableEntryResponse(PointsTableEntryBase):
    id: str
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True

# Points table endpoints
@router.post("/", response_model=PointsTableEntryResponse, status_code=status.HTTP_201_CREATED)
async def create_points_table_entry(
    points_entry: PointsTableEntryCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new points table entry"""

    # Validate tournament exists
    tournament = db.query(Tournament).filter(Tournament.id == points_entry.tournament_id).first()
    if not tournament:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tournament not found"
        )

    # Validate team exists
    team = db.query(Team).filter(Team.id == points_entry.team_id).first()
    if not team:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Team not found"
        )

    # Create new points table entry
    db_points_entry = PointsTableEntry(
        id=str(uuid4()),
        tournament_id=points_entry.tournament_id,
        team_id=points_entry.team_id,
        position=points_entry.position,
        matches_played=points_entry.matches_played,
        matches_won=points_entry.matches_won,
        matches_lost=points_entry.matches_lost,
        matches_tied=points_entry.matches_tied,
        matches_no_result=points_entry.matches_no_result,
        points=points_entry.points,
        net_run_rate=points_entry.net_run_rate
    )

    db.add(db_points_entry)
    db.commit()
    db.refresh(db_points_entry)

    return db_points_entry

@router.get("/", response_model=List[PointsTableEntryResponse])
async def get_points_table_entries(
    tournament_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all points table entries for a tournament with pagination"""
    entries = db.query(PointsTableEntry).filter(PointsTableEntry.tournament_id == tournament_id).offset(skip).limit(limit).all()
    return entries

@router.get("/{entry_id}", response_model=PointsTableEntryResponse)
async def get_points_table_entry(
    entry_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific points table entry by ID"""
    entry = db.query(PointsTableEntry).filter(PointsTableEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Points table entry not found"
        )
    return entry

@router.put("/{entry_id}", response_model=PointsTableEntryResponse)
async def update_points_table_entry(
    entry_id: str,
    points_entry_update: PointsTableEntryUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a points table entry"""
    db_points_entry = db.query(PointsTableEntry).filter(PointsTableEntry.id == entry_id).first()
    if not db_points_entry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Points table entry not found"
        )

    # Update fields
    for key, value in points_entry_update.dict(exclude_unset=True).items():
        setattr(db_points_entry, key, value)

    db.commit()
    db.refresh(db_points_entry)

    return db_points_entry

@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_points_table_entry(
    entry_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a points table entry"""
    entry = db.query(PointsTableEntry).filter(PointsTableEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Points table entry not found"
        )

    db.delete(entry)
    db.commit()

    return None

# Additional endpoints for points calculation
@router.post("/calculate/{tournament_id}", response_model=dict)
async def calculate_points_table(
    tournament_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Calculate and update points table for a tournament automatically"""

    # Get tournament details
    tournament = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not tournament:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tournament not found"
        )

    # Get all matches for the tournament
    matches = db.query(Match).filter(Match.tournament_id == tournament_id).all()

    # Get all teams participating in this tournament
    tournament_teams = db.query(Team).join(
        TournamentTeamRegistration,
        Team.id == TournamentTeamRegistration.team_id
    ).filter(TournamentTeamRegistration.tournament_id == tournament_id).all()

    # Initialize points table entries
    points_table_entries = {}

    for team in tournament_teams:
        points_table_entries[team.id] = {
            'team_id': team.id,
            'matches_played': 0,
            'matches_won': 0,
            'matches_lost': 0,
            'matches_tied': 0,
            'matches_no_result': 0,
            'points': 0,
            'net_run_rate': 0.0
        }

    # Process each match to calculate stats
    for match in matches:
        if match.status == "Cancelled":
            # For cancelled matches, give 2 points to both teams
            team1_entry = points_table_entries.get(match.team1_id)
            team2_entry = points_table_entries.get(match.team2_id)

            if team1_entry:
                team1_entry['matches_played'] += 1
                team1_entry['points'] += 2

            if team2_entry:
                team2_entry['matches_played'] += 1
                team2_entry['points'] += 2

        elif match.status == "Completed":
            # Calculate based on match result
            team1_entry = points_table_entries.get(match.team1_id)
            team2_entry = points_table_entries.get(match.team2_id)

            if team1_entry:
                team1_entry['matches_played'] += 1

            if team2_entry:
                team2_entry['matches_played'] += 1

            # Determine winner (if match has a winner)
            if match.winner_team_id:
                if match.winner_team_id == match.team1_id:
                    if team1_entry:
                        team1_entry['matches_won'] += 1
                        team1_entry['points'] += 2
                    if team2_entry:
                        team2_entry['matches_lost'] += 1
                elif match.winner_team_id == match.team2_id:
                    if team2_entry:
                        team2_entry['matches_won'] += 1
                        team2_entry['points'] += 2
                    if team1_entry:
                        team1_entry['matches_lost'] += 1
            else:
                # Tie or no result match
                if team1_entry:
                    team1_entry['matches_tied'] += 1
                    team1_entry['points'] += 1
                if team2_entry:
                    team2_entry['matches_tied'] += 1
                    team2_entry['points'] += 1

    # Calculate NRR for each team
    for match in matches:
        if match.status == "Completed":
            # This is a simplified version - real NRR calculation would be more complex
            # For now, we'll just set some placeholder values based on match results
            pass

    # Update or create points table entries
    for team_id, stats in points_table_entries.items():
        existing_entry = db.query(PointsTableEntry).filter(
            PointsTableEntry.tournament_id == tournament_id,
            PointsTableEntry.team_id == team_id
        ).first()

        if existing_entry:
            # Update existing entry
            existing_entry.matches_played = stats['matches_played']
            existing_entry.matches_won = stats['matches_won']
            existing_entry.matches_lost = stats['matches_lost']
            existing_entry.matches_tied = stats['matches_tied']
            existing_entry.matches_no_result = stats['matches_no_result']
            existing_entry.points = stats['points']
            # NRR would be calculated here in a real implementation
            existing_entry.net_run_rate = stats['net_run_rate']

            db.commit()
            db.refresh(existing_entry)
        else:
            # Create new entry
            new_entry = PointsTableEntry(
                id=str(uuid4()),
                tournament_id=tournament_id,
                team_id=team_id,
                position=0,  # This will be calculated later
                matches_played=stats['matches_played'],
                matches_won=stats['matches_won'],
                matches_lost=stats['matches_lost'],
                matches_tied=stats['matches_tied'],
                matches_no_result=stats['matches_no_result'],
                points=stats['points'],
                net_run_rate=stats['net_run_rate']
            )

            db.add(new_entry)
            db.commit()
            db.refresh(new_entry)

    return {
        "message": f"Points table calculated for tournament {tournament.name}",
        "tournament_id": tournament_id
    }

@router.get("/tournament/{tournament_id}/standings", response_model=List[dict])
async def get_tournament_standings(
    tournament_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get tournament standings with proper sorting"""

    # Get points table entries for this tournament
    entries = db.query(PointsTableEntry).filter(
        PointsTableEntry.tournament_id == tournament_id
    ).all()

    # Convert to list of dictionaries and sort by points (descending), then NRR (descending)
    standings = []
    for entry in entries:
        team = db.query(Team).filter(Team.id == entry.team_id).first()
        if team:
            standings.append({
                "team_id": entry.team_id,
                "team_name": team.name,
                "position": entry.position,
                "matches_played": entry.matches_played,
                "matches_won": entry.matches_won,
                "matches_lost": entry.matches_lost,
                "matches_tied": entry.matches_tied,
                "points": entry.points,
                "net_run_rate": entry.net_run_rate
            })

    # Sort by points descending, then by NRR descending
    standings.sort(key=lambda x: (-x['points'], -x['net_run_rate']))

    # Update positions
    for i, standing in enumerate(standings):
        standing['position'] = i + 1

    return standings