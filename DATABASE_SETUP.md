# Database Setup Instructions

This document provides instructions for setting up the Supabase database for the CrickHero application.

## Prerequisites

1. A Supabase account (create one at [supabase.com](https://supabase.com))
2. The Supabase project URL
3. The Supabase Anonymous Key

## Database Schema

The following tables need to be created in your Supabase project:

### teams
```sql
CREATE TABLE teams (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  description TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### players
```sql
CREATE TABLE players (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  team_id UUID REFERENCES teams(id),
  role TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### venues
```sql
CREATE TABLE venues (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  location TEXT,
  capacity INTEGER,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### tournaments
```sql
CREATE TABLE tournaments (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  name TEXT NOT NULL,
  start_date DATE,
  end_date DATE,
  status TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### matches
```sql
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
```

### points_table
```sql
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
```

## Setting up Authentication

1. In your Supabase dashboard, go to Authentication > Settings
2. Enable Email/Password authentication
3. Enable Anonymous authentication
4. Configure appropriate settings for your application

## Environment Configuration

After setting up your Supabase project:

1. Get your Supabase Project URL from Settings > API
2. Get your Supabase Anonymous Key from Settings > API
3. Add these values to `frontend/.env.local`:
   ```
   NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
   NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
   ```

## Testing the Connection

To test that your Supabase connection is working:

1. Run the development server: `npm run dev`
2. Visit http://localhost:3000
3. If you see the application loading properly, your Supabase connection is working

## Row Level Security (RLS)

For enhanced security, consider setting up Row Level Security policies on your tables. This ensures that users can only access data they're authorized to view.

Example for teams table:
```sql
CREATE POLICY "Users can view teams" ON teams FOR SELECT USING (true);
CREATE POLICY "Users can insert teams" ON teams FOR INSERT WITH CHECK (true);
CREATE POLICY "Users can update teams" ON teams FOR UPDATE USING (true);
CREATE POLICY "Users can delete teams" ON teams FOR DELETE USING (true);
```