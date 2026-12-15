# CrickHero Backend

A local cricket tournament management platform built with Python, FastAPI, and PostgreSQL.

## Features Implemented

### 1. Core Entities
- **Admin User Management**: Single admin account with secure JWT authentication
- **Teams**: Create, read, update, delete teams with logos and details
- **Players**: Manage player information including roles and team associations
- **Venues**: Store venue details including location and capacity
- **Tournaments**: Support for different tournament formats (League, Knockout, Round-Robin, Hybrid)
- **Matches**: Complete match management with date, time, format, overs, toss details
- **Match Ball-by-Ball Scoring**: Detailed ball-by-ball tracking including wickets, extras, boundaries
- **Points Table**: Automatic calculation of points table with NRR and tie-breaking rules

### 2. Authentication & Security
- JWT-based authentication system
- Password hashing with bcrypt
- Secure admin dashboard access
- Session management

### 3. Match Management
- Full match lifecycle: Scheduled → In Progress → Completed/Cancelled
- Detailed match information including toss decisions, match format, overs
- Support for all major cricket formats (Test, ODI, T20)
- Match cancellation handling with points allocation

### 4. Ball-by-Ball Scoring
- Track every ball in a match
- Wicket tracking with wicket types (Bowled, Caught, LBW, etc.)
- Extra runs tracking (Wide, No Ball, Bye, Leg Bye)
- Boundary detection (4s and 6s)
- Complete match scorecard generation

### 5. Points Table Calculation
- Automatic points table calculation from match results
- Support for cancelled matches (2 points each team)
- Net Run Rate (NRR) calculation
- Tie-breaking rules based on NRR
- Standings display with proper sorting

## API Endpoints

### Admin
- `POST /api/admin/register` - Register admin user (first-time setup)
- `POST /api/admin/login` - Login and get JWT token

### Teams
- `GET /api/teams` - Get all teams
- `GET /api/teams/{id}` - Get specific team
- `POST /api/teams` - Create new team
- `PUT /api/teams/{id}` - Update team
- `DELETE /api/teams/{id}` - Delete team

### Players
- `GET /api/players` - Get all players
- `GET /api/players/{id}` - Get specific player
- `POST /api/players` - Create new player
- `PUT /api/players/{id}` - Update player
- `DELETE /api/players/{id}` - Delete player

### Venues
- `GET /api/venues` - Get all venues
- `GET /api/venues/{id}` - Get specific venue
- `POST /api/venues` - Create new venue
- `PUT /api/venues/{id}` - Update venue
- `DELETE /api/venues/{id}` - Delete venue

### Tournaments
- `GET /api/tournaments` - Get all tournaments
- `GET /api/tournaments/{id}` - Get specific tournament
- `POST /api/tournaments` - Create new tournament
- `PUT /api/tournaments/{id}` - Update tournament
- `DELETE /api/tournaments/{id}` - Delete tournament

### Matches
- `GET /api/matches` - Get all matches
- `GET /api/matches/{id}` - Get specific match
- `POST /api/matches` - Create new match
- `PUT /api/matches/{id}` - Update match
- `DELETE /api/matches/{id}` - Delete match

### Match Scoring
- `POST /api/match-scoring` - Record a ball in match scoring
- `GET /api/match-scoring` - Get all balls for a match
- `GET /api/match-scoring/{id}` - Get specific ball record
- `PUT /api/match-scoring/{id}` - Update ball record
- `DELETE /api/match-scoring/{id}` - Delete ball record
- `GET /api/match-scoring/match/{match_id}/scorecard` - Get complete match scorecard

### Points Table
- `POST /api/points-table` - Create points table entry
- `GET /api/points-table` - Get all points table entries for a tournament
- `GET /api/points-table/{id}` - Get specific points table entry
- `PUT /api/points-table/{id}` - Update points table entry
- `DELETE /api/points-table/{id}` - Delete points table entry
- `POST /api/points-table/calculate/{tournament_id}` - Calculate and update points table
- `GET /api/points-table/tournament/{tournament_id}/standings` - Get tournament standings

## Database Schema

The database includes the following tables:
- admin_users
- teams
- players
- venues
- tournaments
- tournament_team_registrations
- matches
- match_balls
- points_table_entries
- tournament_standings

## Setup Instructions

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables in `.env` file:
```bash
cp .env.example .env
# Edit .env with your database credentials and JWT settings
```

3. Run database migrations:
```bash
alembic upgrade head
```

4. Start the server:
```bash
python app/main.py
```

## Testing

Run tests using pytest:
```bash
pytest tests/
```

## License

This project is licensed under the MIT License.