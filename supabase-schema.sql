-- Supabase Database Schema for CrickHero

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Teams table
CREATE TABLE teams (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  description TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Players table
CREATE TABLE players (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  team_id UUID REFERENCES teams(id),
  role TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Venues table
CREATE TABLE venues (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  location TEXT,
  capacity INTEGER,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Tournaments table
CREATE TABLE tournaments (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  start_date DATE,
  end_date DATE,
  status TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Matches table
CREATE TABLE matches (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  tournament_id UUID REFERENCES tournaments(id),
  team1_id UUID REFERENCES teams(id),
  team2_id UUID REFERENCES teams(id),
  venue_id UUID REFERENCES venues(id),
  match_date DATE,
  result TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Points table
CREATE TABLE points_table (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  tournament_id UUID REFERENCES tournaments(id),
  team_id UUID REFERENCES teams(id),
  matches_played INTEGER,
  wins INTEGER,
  losses INTEGER,
  points INTEGER,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Create indexes for better performance
CREATE INDEX idx_teams_name ON teams(name);
CREATE INDEX idx_players_team_id ON players(team_id);
CREATE INDEX idx_players_name ON players(name);
CREATE INDEX idx_venues_name ON venues(name);
CREATE INDEX idx_tournaments_name ON tournaments(name);
CREATE INDEX idx_tournaments_dates ON tournaments(start_date, end_date);
CREATE INDEX idx_matches_tournament_id ON matches(tournament_id);
CREATE INDEX idx_matches_team1_id ON matches(team1_id);
CREATE INDEX idx_matches_team2_id ON matches(team2_id);
CREATE INDEX idx_matches_venue_id ON matches(venue_id);
CREATE INDEX idx_points_table_tournament_id ON points_table(tournament_id);
CREATE INDEX idx_points_table_team_id ON points_table(team_id);

-- Enable Row Level Security (RLS)
ALTER TABLE teams ENABLE ROW LEVEL SECURITY;
ALTER TABLE players ENABLE ROW LEVEL SECURITY;
ALTER TABLE venues ENABLE ROW LEVEL SECURITY;
ALTER TABLE tournaments ENABLE ROW LEVEL SECURITY;
ALTER TABLE matches ENABLE ROW LEVEL SECURITY;
ALTER TABLE points_table ENABLE ROW LEVEL SECURITY;

-- Create RLS policies for teams
CREATE POLICY "Users can view teams" ON teams FOR SELECT USING (true);
CREATE POLICY "Users can insert teams" ON teams FOR INSERT WITH CHECK (true);
CREATE POLICY "Users can update teams" ON teams FOR UPDATE USING (true);
CREATE POLICY "Users can delete teams" ON teams FOR DELETE USING (true);

-- Create RLS policies for players
CREATE POLICY "Users can view players" ON players FOR SELECT USING (true);
CREATE POLICY "Users can insert players" ON players FOR INSERT WITH CHECK (true);
CREATE POLICY "Users can update players" ON players FOR UPDATE USING (true);
CREATE POLICY "Users can delete players" ON players FOR DELETE USING (true);

-- Create RLS policies for venues
CREATE POLICY "Users can view venues" ON venues FOR SELECT USING (true);
CREATE POLICY "Users can insert venues" ON venues FOR INSERT WITH CHECK (true);
CREATE POLICY "Users can update venues" ON venues FOR UPDATE USING (true);
CREATE POLICY "Users can delete venues" ON venues FOR DELETE USING (true);

-- Create RLS policies for tournaments
CREATE POLICY "Users can view tournaments" ON tournaments FOR SELECT USING (true);
CREATE POLICY "Users can insert tournaments" ON tournaments FOR INSERT WITH CHECK (true);
CREATE POLICY "Users can update tournaments" ON tournaments FOR UPDATE USING (true);
CREATE POLICY "Users can delete tournaments" ON tournaments FOR DELETE USING (true);

-- Create RLS policies for matches
CREATE POLICY "Users can view matches" ON matches FOR SELECT USING (true);
CREATE POLICY "Users can insert matches" ON matches FOR INSERT WITH CHECK (true);
CREATE POLICY "Users can update matches" ON matches FOR UPDATE USING (true);
CREATE POLICY "Users can delete matches" ON matches FOR DELETE USING (true);

-- Create RLS policies for points_table
CREATE POLICY "Users can view points table" ON points_table FOR SELECT USING (true);
CREATE POLICY "Users can insert points table" ON points_table FOR INSERT WITH CHECK (true);
CREATE POLICY "Users can update points table" ON points_table FOR UPDATE USING (true);
CREATE POLICY "Users can delete points table" ON points_table FOR DELETE USING (true);

-- Create a function to automatically update the updated_at column
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create triggers for automatic updated_at timestamp updates
CREATE TRIGGER update_teams_updated_at
  BEFORE UPDATE ON teams
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_players_updated_at
  BEFORE UPDATE ON players
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_venues_updated_at
  BEFORE UPDATE ON venues
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_tournaments_updated_at
  BEFORE UPDATE ON tournaments
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_matches_updated_at
  BEFORE UPDATE ON matches
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_points_table_updated_at
  BEFORE UPDATE ON points_table
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();