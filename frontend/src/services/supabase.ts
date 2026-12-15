import { supabase } from '../../supabase.config';
import { Team, Player, Venue, Tournament, Match, PointsTable } from '../types';

// Generic Supabase service functions
export const supabaseService = {
  // Teams operations
  getTeams: async (): Promise<Team[]> => {
    const { data, error } = await supabase
      .from('teams')
      .select('*')
      .order('created_at', { ascending: false });

    if (error) {
      throw new Error(`Failed to fetch teams: ${error.message}`);
    }

    return data as Team[];
  },

  createTeam: async (teamData: Omit<Team, 'id' | 'created_at' | 'updated_at'>): Promise<Team> => {
    const { data, error } = await supabase
      .from('teams')
      .insert([teamData])
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to create team: ${error.message}`);
    }

    return data as Team;
  },

  updateTeam: async (id: string, teamData: Partial<Team>): Promise<Team> => {
    const { data, error } = await supabase
      .from('teams')
      .update(teamData)
      .eq('id', id)
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to update team: ${error.message}`);
    }

    return data as Team;
  },

  deleteTeam: async (id: string): Promise<void> => {
    const { error } = await supabase
      .from('teams')
      .delete()
      .eq('id', id);

    if (error) {
      throw new Error(`Failed to delete team: ${error.message}`);
    }
  },

  // Players operations
  getPlayers: async (): Promise<Player[]> => {
    const { data, error } = await supabase
      .from('players')
      .select('*')
      .order('created_at', { ascending: false });

    if (error) {
      throw new Error(`Failed to fetch players: ${error.message}`);
    }

    return data as Player[];
  },

  createPlayer: async (playerData: Omit<Player, 'id' | 'created_at' | 'updated_at'>): Promise<Player> => {
    const { data, error } = await supabase
      .from('players')
      .insert([playerData])
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to create player: ${error.message}`);
    }

    return data as Player;
  },

  updatePlayer: async (id: string, playerData: Partial<Player>): Promise<Player> => {
    const { data, error } = await supabase
      .from('players')
      .update(playerData)
      .eq('id', id)
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to update player: ${error.message}`);
    }

    return data as Player;
  },

  deletePlayer: async (id: string): Promise<void> => {
    const { error } = await supabase
      .from('players')
      .delete()
      .eq('id', id);

    if (error) {
      throw new Error(`Failed to delete player: ${error.message}`);
    }
  },

  // Venues operations
  getVenues: async (): Promise<Venue[]> => {
    const { data, error } = await supabase
      .from('venues')
      .select('*')
      .order('created_at', { ascending: false });

    if (error) {
      throw new Error(`Failed to fetch venues: ${error.message}`);
    }

    return data as Venue[];
  },

  createVenue: async (venueData: Omit<Venue, 'id' | 'created_at' | 'updated_at'>): Promise<Venue> => {
    const { data, error } = await supabase
      .from('venues')
      .insert([venueData])
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to create venue: ${error.message}`);
    }

    return data as Venue;
  },

  updateVenue: async (id: string, venueData: Partial<Venue>): Promise<Venue> => {
    const { data, error } = await supabase
      .from('venues')
      .update(venueData)
      .eq('id', id)
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to update venue: ${error.message}`);
    }

    return data as Venue;
  },

  deleteVenue: async (id: string): Promise<void> => {
    const { error } = await supabase
      .from('venues')
      .delete()
      .eq('id', id);

    if (error) {
      throw new Error(`Failed to delete venue: ${error.message}`);
    }
  },

  // Tournaments operations
  getTournaments: async (): Promise<Tournament[]> => {
    const { data, error } = await supabase
      .from('tournaments')
      .select('*')
      .order('created_at', { ascending: false });

    if (error) {
      throw new Error(`Failed to fetch tournaments: ${error.message}`);
    }

    return data as Tournament[];
  },

  createTournament: async (tournamentData: Omit<Tournament, 'id' | 'created_at' | 'updated_at'>): Promise<Tournament> => {
    const { data, error } = await supabase
      .from('tournaments')
      .insert([tournamentData])
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to create tournament: ${error.message}`);
    }

    return data as Tournament;
  },

  updateTournament: async (id: string, tournamentData: Partial<Tournament>): Promise<Tournament> => {
    const { data, error } = await supabase
      .from('tournaments')
      .update(tournamentData)
      .eq('id', id)
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to update tournament: ${error.message}`);
    }

    return data as Tournament;
  },

  deleteTournament: async (id: string): Promise<void> => {
    const { error } = await supabase
      .from('tournaments')
      .delete()
      .eq('id', id);

    if (error) {
      throw new Error(`Failed to delete tournament: ${error.message}`);
    }
  },

  // Matches operations
  getMatches: async (): Promise<Match[]> => {
    const { data, error } = await supabase
      .from('matches')
      .select('*')
      .order('created_at', { ascending: false });

    if (error) {
      throw new Error(`Failed to fetch matches: ${error.message}`);
    }

    return data as Match[];
  },

  createMatch: async (matchData: Omit<Match, 'id' | 'created_at' | 'updated_at'>): Promise<Match> => {
    const { data, error } = await supabase
      .from('matches')
      .insert([matchData])
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to create match: ${error.message}`);
    }

    return data as Match;
  },

  updateMatch: async (id: string, matchData: Partial<Match>): Promise<Match> => {
    const { data, error } = await supabase
      .from('matches')
      .update(matchData)
      .eq('id', id)
      .select()
      .single();

    if (error) {
      throw new Error(`Failed to update match: ${error.message}`);
    }

    return data as Match;
  },

  deleteMatch: async (id: string): Promise<void> => {
    const { error } = await supabase
      .from('matches')
      .delete()
      .eq('id', id);

    if (error) {
      throw new Error(`Failed to delete match: ${error.message}`);
    }
  },

  // Points table operations
  getPointsTable: async (): Promise<PointsTable[]> => {
    const { data, error } = await supabase
      .from('points_table')
      .select('*')
      .order('created_at', { ascending: false });

    if (error) {
      throw new Error(`Failed to fetch points table: ${error.message}`);
    }

    return data as PointsTable[];
  },

  // Authentication methods
  login: async (email: string, password: string) => {
    const { data, error } = await supabase.auth.signInWithPassword({
      email,
      password,
    });

    if (error) {
      throw new Error(`Login failed: ${error.message}`);
    }

    return data;
  },

  logout: async () => {
    const { error } = await supabase.auth.signOut();

    if (error) {
      throw new Error(`Logout failed: ${error.message}`);
    }
  },
};