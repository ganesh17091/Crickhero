# Cricket Management Platform - Database Design

## Overview
This document outlines the database schema for a local cricket tournament management platform with a single admin account.

## Entities

### 1. Admin User
- id: UUID (Primary Key)
- username: String (Unique)
- password_hash: String
- created_at: DateTime
- updated_at: DateTime

### 2. Team
- id: UUID (Primary Key)
- name: String (Unique)
- logo_url: String (Optional)
- founded_year: Integer (Optional)
- description: Text (Optional)
- created_at: DateTime
- updated_at: DateTime

### 3. Player
- id: UUID (Primary Key)
- first_name: String
- last_name: String
- date_of_birth: Date
- role: String (Batsman, Bowler, All-Rounder, Wicket-Keeper)
- team_id: UUID (Foreign Key to Team)
- created_at: DateTime
- updated_at: DateTime

### 4. Venue
- id: UUID (Primary Key)
- name: String
- city: String
- country: String
- capacity: Integer (Optional)
- created_at: DateTime
- updated_at: DateTime

### 5. Tournament
- id: UUID (Primary Key)
- name: String
- description: Text (Optional)
- start_date: Date
- end_date: Date
- format: String (League, Knockout, Round-Robin, Hybrid)
- status: String (Scheduled, Ongoing, Completed, Cancelled)
- created_at: DateTime
- updated_at: DateTime

### 6. Tournament Team Registration
- id: UUID (Primary Key)
- tournament_id: UUID (Foreign Key to Tournament)
- team_id: UUID (Foreign Key to Team)
- registered_at: DateTime

### 7. Match
- id: UUID (Primary Key)
- tournament_id: UUID (Foreign Key to Tournament, Optional)
- team1_id: UUID (Foreign Key to Team)
- team2_id: UUID (Foreign Key to Team)
- venue_id: UUID (Foreign Key to Venue)
- match_date: DateTime
- match_format: String (Test, ODI, T20)
- overs: Integer
- toss_winner_team_id: UUID (Foreign Key to Team, Optional)
- toss_decision: String (Bat, Field) (Optional)
- status: String (Scheduled, In Progress, Completed, Cancelled)
- team1_score: Integer (Optional)
- team1_wickets: Integer (Optional)
- team1_overs_batted: Float (Optional)
- team2_score: Integer (Optional)
- team2_wickets: Integer (Optional)
- team2_overs_batted: Float (Optional)
- winner_team_id: UUID (Foreign Key to Team, Optional)
- created_at: DateTime
- updated_at: DateTime

### 8. Match Ball-by-Ball Score
- id: UUID (Primary Key)
- match_id: UUID (Foreign Key to Match)
- ball_number: Integer
- innings: Integer (1 or 2)
- batsman_id: UUID (Foreign Key to Player, Optional)
- bowler_id: UUID (Foreign Key to Player, Optional)
- runs_scored: Integer
- is_wicket: Boolean
- wicket_type: String (Bowled, Caught, LBW, Run Out, Stumped, Hit Wicket) (Optional)
- extra_type: String (Wide, No Ball, Bye, Leg Bye) (Optional)
- extra_runs: Integer (Optional)
- created_at: DateTime

### 9. Points Table Entry
- id: UUID (Primary Key)
- tournament_id: UUID (Foreign Key to Tournament)
- team_id: UUID (Foreign Key to Team)
- position: Integer
- matches_played: Integer
- matches_won: Integer
- matches_lost: Integer
- matches_tied: Integer
- matches_no_result: Integer
- points: Integer
- net_run_rate: Float
- created_at: DateTime
- updated_at: DateTime

### 10. Tournament Standings
- id: UUID (Primary Key)
- tournament_id: UUID (Foreign Key to Tournament)
- team_id: UUID (Foreign Key to Team)
- group_name: String (Optional)
- position: Integer
- matches_played: Integer
- matches_won: Integer
- matches_lost: Integer
- matches_tied: Integer
- matches_no_result: Integer
- points: Integer
- net_run_rate: Float
- created_at: DateTime
- updated_at: DateTime