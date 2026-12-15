import { Team, Player, Venue, Tournament, Match, PointsTable } from '../types';
import { supabaseService } from './supabase';

// Generic API service functions
export const apiService = {
  // Auth endpoints
  login: async (email: string, password: string) => {
    return supabaseService.login(email, password);
  },

  logout: async () => {
    return supabaseService.logout();
  },

  // Team endpoints
  getTeams: async (): Promise<Team[]> => {
    return supabaseService.getTeams();
  },

  createTeam: async (teamData: Omit<Team, 'id' | 'created_at' | 'updated_at'>): Promise<Team> => {
    return supabaseService.createTeam(teamData);
  },

  updateTeam: async (id: string, teamData: Partial<Team>): Promise<Team> => {
    return supabaseService.updateTeam(id, teamData);
  },

  deleteTeam: async (id: string): Promise<void> => {
    return supabaseService.deleteTeam(id);
  },

  // Player endpoints
  getPlayers: async (): Promise<Player[]> => {
    return supabaseService.getPlayers();
  },

  createPlayer: async (playerData: Omit<Player, 'id' | 'created_at' | 'updated_at'>): Promise<Player> => {
    return supabaseService.createPlayer(playerData);
  },

  updatePlayer: async (id: string, playerData: Partial<Player>): Promise<Player> => {
    return supabaseService.updatePlayer(id, playerData);
  },

  deletePlayer: async (id: string): Promise<void> => {
    return supabaseService.deletePlayer(id);
  },

  // Venue endpoints
  getVenues: async (): Promise<Venue[]> => {
    return supabaseService.getVenues();
  },

  createVenue: async (venueData: Omit<Venue, 'id' | 'created_at' | 'updated_at'>): Promise<Venue> => {
    return supabaseService.createVenue(venueData);
  },

  updateVenue: async (id: string, venueData: Partial<Venue>): Promise<Venue> => {
    return supabaseService.updateVenue(id, venueData);
  },

  deleteVenue: async (id: string): Promise<void> => {
    return supabaseService.deleteVenue(id);
  },

  // Tournament endpoints
  getTournaments: async (): Promise<Tournament[]> => {
    return supabaseService.getTournaments();
  },

  createTournament: async (tournamentData: Omit<Tournament, 'id' | 'created_at' | 'updated_at'>): Promise<Tournament> => {
    return supabaseService.createTournament(tournamentData);
  },

  updateTournament: async (id: string, tournamentData: Partial<Tournament>): Promise<Tournament> => {
    return supabaseService.updateTournament(id, tournamentData);
  },

  deleteTournament: async (id: string): Promise<void> => {
    return supabaseService.deleteTournament(id);
  },

  // Match endpoints
  getMatches: async (): Promise<Match[]> => {
    return supabaseService.getMatches();
  },

  createMatch: async (matchData: Omit<Match, 'id' | 'created_at' | 'updated_at'>): Promise<Match> => {
    return supabaseService.createMatch(matchData);
  },

  updateMatch: async (id: string, matchData: Partial<Match>): Promise<Match> => {
    return supabaseService.updateMatch(id, matchData);
  },

  deleteMatch: async (id: string): Promise<void> => {
    return supabaseService.deleteMatch(id);
  },

  // Points table endpoints
  getPointsTable: async (): Promise<PointsTable[]> => {
    return supabaseService.getPointsTable();
  },
};