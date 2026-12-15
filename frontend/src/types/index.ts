export interface Team {
  id: string;
  name: string;
  coach: string;
  founded: string;
  created_at: string;
  updated_at: string;
}

export interface Player {
  id: string;
  first_name: string;
  last_name: string;
  date_of_birth: string;
  role: string;
  team_id: string;
  created_at: string;
  updated_at: string;
}

export interface Venue {
  id: string;
  name: string;
  city: string;
  country: string;
  capacity: string;
  created_at: string;
  updated_at: string;
}

export interface Tournament {
  id: string;
  name: string;
  start_date: string;
  end_date: string;
  venue_id: string;
  created_at: string;
  updated_at: string;
}

export interface Match {
  id: string;
  team1_id: string;
  team2_id: string;
  venue_id: string;
  match_date: string;
  status: string;
  created_at: string;
  updated_at: string;
}

export interface PointsTable {
  id: string;
  team_id: string;
  matches_played: number;
  wins: number;
  losses: number;
  points: number;
  created_at: string;
  updated_at: string;
}

export interface Team {
  id: string;
  name: string;
  logo_url?: string;
  coach?: string;         // <-- Add '?' to make optional
  founded?: string | number; // <-- Add '?' to make optional (keep existing type)
  founded_year?: number;
  description?: string;
  created_at: string;
  updated_at?: string;
}