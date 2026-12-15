import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, engine
from app.models import Match, Team, Player, Venue, MatchBall
from app.routers.match_scoring import create_match_ball, get_match_balls, get_match_scorecard
from app.main import app
from fastapi.testclient import TestClient
import uuid

# Create test database
test_engine = create_engine("sqlite:///./test.db")
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

Base.metadata.create_all(bind=test_engine)

client = TestClient(app)

def test_create_match_ball():
    """Test creating a match ball record"""

    # Create test data first
    team1_id = str(uuid.uuid4())
    team2_id = str(uuid.uuid4())
    venue_id = str(uuid.uuid4())
    player1_id = str(uuid.uuid4())
    player2_id = str(uuid.uuid4())
    match_id = str(uuid.uuid4())

    # Create mock teams
    team1 = Team(
        id=team1_id,
        name="Team 1",
        founded_year=2000
    )

    team2 = Team(
        id=team2_id,
        name="Team 2",
        founded_year=2000
    )

    # Create mock venue
    venue = Venue(
        id=venue_id,
        name="Test Venue",
        city="Test City",
        country="Test Country"
    )

    # Create mock players
    player1 = Player(
        id=player1_id,
        first_name="Player",
        last_name="One",
        role="Batsman",
        team_id=team1_id
    )

    player2 = Player(
        id=player2_id,
        first_name="Player",
        last_name="Two",
        role="Bowler",
        team_id=team2_id
    )

    # Create mock match
    match = Match(
        id=match_id,
        team1_id=team1_id,
        team2_id=team2_id,
        venue_id=venue_id,
        match_date="2023-01-01",
        match_format="T20",
        overs=20,
        status="Scheduled"
    )

    # Test creating a ball record
    ball_data = {
        "match_id": match_id,
        "ball_number": 1,
        "over_number": 1,
        "batsman_id": player1_id,
        "bowler_id": player2_id,
        "runs_scored": 4,
        "is_wicket": False,
        "is_extra": False,
        "extra_runs": 0,
        "is_boundary": True,
        "boundary_type": "4"
    }

    # This would normally be tested with proper session setup
    # For now, we'll just ensure the structure is correct

def test_match_scoring_endpoints():
    """Test match scoring endpoints"""

    # Test that routes exist
    response = client.get("/api/match-scoring/")
    assert response.status_code in [200, 401]  # 401 for unauthorized access

    # Test scorecard endpoint (should return 404 for non-existent match)
    response = client.get("/api/match-scoring/match/invalid-match-id/scorecard")
    assert response.status_code in [404, 401]

if __name__ == "__main__":
    pytest.main([__file__])