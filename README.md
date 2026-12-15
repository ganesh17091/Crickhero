# CrickHero - Cricket Management Platform

A comprehensive cricket management platform with admin dashboard built with Next.js, TypeScript, and Tailwind CSS.

[![GitHub](https://img.shields.io/github/repo-size/ganesh17091/Crickhero)](https://github.com/ganesh17091/Crickhero)
[![License](https://img.shields.io/github/license/ganesh17091/Crickhero)](https://github.com/ganesh17091/Crickhero/blob/main/LICENSE)

Repository: [https://github.com/ganesh17091/Crickhero](https://github.com/ganesh17091/Crickhero)

## Project Overview

CrickHero is a full-featured cricket management platform that allows administrators to manage teams, players, venues, tournaments, matches, and points tables. The platform features a responsive admin dashboard with authentication and a complete CRUD system for all cricket-related data.

## Project Structure

```
.
├── frontend/
│   ├── src/
│   │   ├── components/           # Reusable UI components
│   │   ├── hooks/                # Custom React hooks
│   │   ├── pages/                # Page components
│   │   │   ├── admin/            # Admin dashboard and protected routes
│   │   │   ├── auth/             # Authentication pages
│   │   └── services/             # API service layer
│   │   ├── types/                # TypeScript interfaces
│   │   ├── middleware.ts         # Authentication middleware
│   │   └── utils/                # Utility functions
│   ├── public/                   # Static assets
│   └── styles/                   # Global styles
├── supabase.config.ts            # Supabase client configuration
└── SUPABASE_SCHEMA.md            # Database schema documentation
```

## Features Implemented

### Admin Dashboard
- Responsive admin interface with sidebar navigation
- Dashboard overview with key metrics and quick actions
- Protected routes with authentication middleware

### Authentication System
- Login page with form validation
- Authentication hook for managing session state
- Middleware protection for protected routes
- 404 page for unauthorized access

### Data Management Pages
- Teams management (CRUD operations)
- Players management (CRUD operations)
- Venues management (CRUD operations)
- Tournaments management (CRUD operations)
- Matches management (CRUD operations)
- Points table display

### Supabase Integration
- Database connection using Supabase client
- Service layer for all database operations
- Type-safe data handling with TypeScript interfaces
- Environment configuration for Supabase credentials

## Getting Started

1. Install dependencies:
```bash
npm install
```

2. Set up Supabase:
   - Create a new Supabase project at [supabase.com](https://supabase.com)
   - Get your Supabase URL and Anonymous Key from the project settings
   - Add these values to your `.env.local` file in the frontend directory:
     ```
     NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
     NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
     ```

3. Run the development server:
```bash
npm run dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser

## Supabase Database Schema

The application requires the following tables in your Supabase database:

### teams
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | Text | Team name |
| description | Text | Team description |
| created_at | Timestamp | When team was created |
| updated_at | Timestamp | When team was last updated |

### players
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | Text | Player name |
| team_id | UUID | Foreign key to teams table |
| role | Text | Player's role (batsman, bowler, etc.) |
| created_at | Timestamp | When player was created |
| updated_at | Timestamp | When player was last updated |

### venues
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | Text | Venue name |
| location | Text | Venue location |
| capacity | Integer | Seating capacity |
| created_at | Timestamp | When venue was created |
| updated_at | Timestamp | When venue was last updated |

### tournaments
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | Text | Tournament name |
| start_date | Date | Tournament start date |
| end_date | Date | Tournament end date |
| status | Text | Tournament status (upcoming, ongoing, completed) |
| created_at | Timestamp | When tournament was created |
| updated_at | Timestamp | When tournament was last updated |

### matches
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| tournament_id | UUID | Foreign key to tournaments table |
| team1_id | UUID | First team ID |
| team2_id | UUID | Second team ID |
| venue_id | UUID | Foreign key to venues table |
| match_date | Date | Match date |
| result | Text | Match result |
| created_at | Timestamp | When match was created |
| updated_at | Timestamp | When match was last updated |

### points_table
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| tournament_id | UUID | Foreign key to tournaments table |
| team_id | UUID | Foreign key to teams table |
| matches_played | Integer | Number of matches played |
| wins | Integer | Number of wins |
| losses | Integer | Number of losses |
| points | Integer | Total points |
| created_at | Timestamp | When record was created |
| updated_at | Timestamp | When record was last updated |

## API Integration

The application uses Supabase for all database operations through a service layer:

1. `supabase.config.ts` - Initializes the Supabase client
2. `supabase.ts` - Provides database operations using the Supabase client
3. `api.ts` - Exposes a unified API interface that uses the Supabase service

All data operations are performed through the `apiService` which internally uses Supabase:

```typescript
import { apiService } from '../services/api';

// Get all teams
const teams = await apiService.getTeams();

// Create a new team
const newTeam = await apiService.createTeam({
  name: 'Team Name',
  description: 'Team description',
  // other fields...
});

// Update a team
const updatedTeam = await apiService.updateTeam('team-id', {
  name: 'Updated Team Name'
});

// Delete a team
await apiService.deleteTeam('team-id');
```

## Development Notes

### Authentication Flow
1. Users navigate to `/auth/login`
2. After successful login, token is stored in localStorage
3. Middleware checks for token on protected routes
4. If no token or invalid token, redirect to login page
5. If authenticated, access protected pages

### API Service Layer
The `api.ts` service provides a clean interface for all backend calls with proper error handling.

### TypeScript Types
All components use TypeScript interfaces defined in `src/types/index.ts` for type safety.

## Next Steps

1. Implement full authentication flow with JWT tokens
2. Add proper error handling and loading states
3. Enhance UI/UX with more interactive elements
4. Add unit tests for components and services
5. Implement data validation and sanitization
6. Add search and filtering capabilities
7. Implement data export functionality

## Technologies Used

- **Next.js** - React framework for production
- **TypeScript** - Typed JavaScript for better development experience
- **Tailwind CSS** - Utility-first CSS framework
- **Supabase** - Backend-as-a-Service for database and authentication
- **React** - User interface library
- **React Hook Form** - Form handling library
- **Zod** - TypeScript-first schema validation

## License

This project is licensed under the MIT License.