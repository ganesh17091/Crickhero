from sqlalchemy import Column, UUID, String, Integer, DateTime, Date, Boolean, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

# Admin User Model
class AdminUser(Base):
    __tablename__ = "admin_users"

    id = Column(UUID, primary_key=True)
    username = Column(String, unique=True, index=True)
    password_hash = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Team Model
class Team(Base):
    __tablename__ = "teams"

    id = Column(UUID, primary_key=True)
    name = Column(String, unique=True, index=True)
    logo_url = Column(String)
    founded_year = Column(Integer)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Player Model
class Player(Base):
    __tablename__ = "players"

    id = Column(UUID, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)
    date_of_birth = Column(Date)
    role = Column(String)  # Batsman, Bowler, All-Rounder, Wicket-Keeper
    team_id = Column(UUID, ForeignKey("teams.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship
    team = relationship("Team", back_populates="players")

# Venue Model
class Venue(Base):
    __tablename__ = "venues"

    id = Column(UUID, primary_key=True)
    name = Column(String)
    city = Column(String)
    country = Column(String)
    capacity = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Tournament Model
class Tournament(Base):
    __tablename__ = "tournaments"

    id = Column(UUID, primary_key=True)
    name = Column(String)
    description = Column(Text)
    start_date = Column(Date)
    end_date = Column(Date)
    format = Column(String)  # League, Knockout, Round-Robin, Hybrid
    status = Column(String)  # Scheduled, Ongoing, Completed, Cancelled
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Tournament Team Registration Model
class TournamentTeamRegistration(Base):
    __tablename__ = "tournament_team_registrations"

    id = Column(UUID, primary_key=True)
    tournament_id = Column(UUID, ForeignKey("tournaments.id"))
    team_id = Column(UUID, ForeignKey("teams.id"))
    registered_at = Column(DateTime, default=datetime.utcnow)

# Match Model
class Match(Base):
    __tablename__ = "matches"

    id = Column(UUID, primary_key=True)
    tournament_id = Column(UUID, ForeignKey("tournaments.id"))
    team1_id = Column(UUID, ForeignKey("teams.id"))
    team2_id = Column(UUID, ForeignKey("teams.id"))
    venue_id = Column(UUID, ForeignKey("venues.id"))
    match_date = Column(DateTime)
    match_format = Column(String)  # Test, ODI, T20
    overs = Column(Integer)
    toss_winner_team_id = Column(UUID, ForeignKey("teams.id"))
    toss_decision = Column(String)  # Bat, Field
    status = Column(String)  # Scheduled, In Progress, Completed, Cancelled
    team1_score = Column(Integer)
    team1_wickets = Column(Integer)
    team1_overs_batted = Column(Float)
    team2_score = Column(Integer)
    team2_wickets = Column(Integer)
    team2_overs_batted = Column(Float)
    winner_team_id = Column(UUID, ForeignKey("teams.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Match Ball-by-Ball Score Model
class MatchBall(Base):
    __tablename__ = "match_balls"

    id = Column(UUID, primary_key=True)
    match_id = Column(UUID, ForeignKey("matches.id"))
    ball_number = Column(Integer)
    over_number = Column(Integer)
    batsman_id = Column(UUID, ForeignKey("players.id"))
    bowler_id = Column(UUID, ForeignKey("players.id"))
    runs_scored = Column(Integer)
    is_wicket = Column(Boolean, default=False)
    wicket_type = Column(String)  # Bowled, Caught, LBW, Run Out, Stumped, Hit Wicket
    is_extra = Column(Boolean, default=False)
    extra_type = Column(String)  # Wide, No Ball, Bye, Leg Bye
    extra_runs = Column(Integer)
    is_boundary = Column(Boolean, default=False)
    boundary_type = Column(String)  # 4 or 6
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Points Table Entry Model
class PointsTableEntry(Base):
    __tablename__ = "points_table_entries"

    id = Column(UUID, primary_key=True)
    tournament_id = Column(UUID, ForeignKey("tournaments.id"))
    team_id = Column(UUID, ForeignKey("teams.id"))
    position = Column(Integer)
    matches_played = Column(Integer)
    matches_won = Column(Integer)
    matches_lost = Column(Integer)
    matches_tied = Column(Integer)
    matches_no_result = Column(Integer)
    points = Column(Integer)
    net_run_rate = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Tournament Standings Model
class TournamentStandings(Base):
    __tablename__ = "tournament_standings"

    id = Column(UUID, primary_key=True)
    tournament_id = Column(UUID, ForeignKey("tournaments.id"))
    team_id = Column(UUID, ForeignKey("teams.id"))
    group_name = Column(String)
    position = Column(Integer)
    matches_played = Column(Integer)
    matches_won = Column(Integer)
    matches_lost = Column(Integer)
    matches_tied = Column(Integer)
    matches_no_result = Column(Integer)
    points = Column(Integer)
    net_run_rate = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Set up relationships
Team.players = relationship("Player", order_by=Player.id, back_populates="team")
Tournament.teams = relationship("TournamentTeamRegistration", order_by=TournamentTeamRegistration.id)