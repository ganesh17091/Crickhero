import React, { useState, useEffect } from 'react';
import Layout from '../components/Layout';
import { Match } from '../types';

const MatchesPage: React.FC = () => {
  const [matches, setMatches] = useState<Match[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showModal, setShowModal] = useState(false);
  const [editingMatch, setEditingMatch] = useState<Match | null>(null);
  const [formData, setFormData] = useState({
    team1_id: '',
    team2_id: '',
    venue_id: '',
    match_date: '',
    status: 'scheduled'
  });

  useEffect(() => {
    fetchMatches();
  }, []);

  const fetchMatches = async () => {
    try {
      // In a real app, this would be an actual API call
      // const response = await fetch('/api/matches');
      // const data = await response.json();

      // Mock data for demonstration
      const mockMatches: Match[] = [
        {
          id: '1',
          team1_id: '1',
          team2_id: '2',
          venue_id: '1',
          match_date: '2023-05-10T10:00:00Z',
          status: 'scheduled',
          created_at: '2023-01-01T00:00:00Z',
          updated_at: '2023-01-01T00:00:00Z'
        },
        {
          id: '2',
          team1_id: '2',
          team2_id: '3',
          venue_id: '2',
          match_date: '2023-05-12T14:00:00Z',
          status: 'scheduled',
          created_at: '2023-01-01T00:00:00Z',
          updated_at: '2023-01-01T00:00:00Z'
        }
      ];

      setMatches(mockMatches);
      setLoading(false);
    } catch (err) {
      setError('Failed to fetch matches');
      setLoading(false);
    }
  };

  const handleCreateMatch = () => {
    setEditingMatch(null);
    setFormData({
      team1_id: '',
      team2_id: '',
      venue_id: '',
      match_date: '',
      status: 'scheduled'
    });
    setShowModal(true);
  };

  const handleEditMatch = (match: Match) => {
    setEditingMatch(match);
    setFormData({
      team1_id: match.team1_id || '',
      team2_id: match.team2_id || '',
      venue_id: match.venue_id || '',
      match_date: match.match_date ? new Date(match.match_date).toISOString().split('T')[0] : '',
      status: match.status || 'scheduled'
    });
    setShowModal(true);
  };

  const handleDeleteMatch = async (id: string) => {
    if (window.confirm('Are you sure you want to delete this match?')) {
      try {
        // In a real app, this would be an actual API call
        // await fetch(`/api/matches/${id}`, { method: 'DELETE' });

        // Mock deletion
        setMatches(matches.filter(match => match.id !== id));
      } catch (err) {
        setError('Failed to delete match');
      }
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    try {
      // In a real app, this would be an actual API call
      if (editingMatch) {
        // Update existing match
        // await fetch(`/api/matches/${editingMatch.id}`, {
        //   method: 'PUT',
        //   headers: { 'Content-Type': 'application/json' },
        //   body: JSON.stringify(formData)
        // });

        // Mock update
        setMatches(matches.map(match =>
          match.id === editingMatch.id ? { ...match, ...formData } : match
        ));
      } else {
        // Create new match
        // const response = await fetch('/api/matches', {
        //   method: 'POST',
        //   headers: { 'Content-Type': 'application/json' },
        //   body: JSON.stringify(formData)
        // });
        // const newMatch = await response.json();

        // Mock creation
        const newMatch: Match = {
          id: (matches.length + 1).toString(),
          ...formData,
          match_date: formData.match_date + 'T00:00:00Z',
          created_at: new Date().toISOString(),
          updated_at: new Date().toISOString()
        };
        setMatches([...matches, newMatch]);
      }

      setShowModal(false);
    } catch (err) {
      setError('Failed to save match');
    }
  };

  if (loading) {
    return (
      <Layout title="Matches">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
        </div>
      </Layout>
    );
  }

  if (error) {
    return (
      <Layout title="Matches">
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative" role="alert">
          <strong className="font-bold">Error! </strong>
          <span className="block sm:inline">{error}</span>
        </div>
      </Layout>
    );
  }

  return (
    <Layout title="Matches">
      <div className="mb-8">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-bold text-gray-900">Matches Management</h1>
          <button
            onClick={handleCreateMatch}
            className="bg-blue-600 hover:bg-blue-700 text-white py-2 px-4 rounded-md transition duration-200 flex items-center"
          >
            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            Add New Match
          </button>
        </div>

        <div className="bg-white shadow rounded-lg overflow-hidden">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Teams</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Venue</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {matches.map((match) => (
                <tr key={match.id}>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                    {match.team1_id} vs {match.team2_id}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{match.venue_id}</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {new Date(match.match_date).toLocaleDateString()}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full
                      ${match.status === 'scheduled' ? 'bg-blue-100 text-blue-800' :
                        match.status === 'completed' ? 'bg-green-100 text-green-800' :
                        'bg-yellow-100 text-yellow-800'}`}>
                      {match.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <button
                      onClick={() => handleEditMatch(match)}
                      className="text-blue-600 hover:text-blue-900 mr-3"
                    >
                      Edit
                    </button>
                    <button
                      onClick={() => handleDeleteMatch(match.id)}
                      className="text-red-600 hover:text-red-900"
                    >
                      Delete
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Modal for adding/editing match */}
      {showModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg shadow-xl w-full max-w-md">
            <div className="p-6">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">
                {editingMatch ? 'Edit Match' : 'Add New Match'}
              </h2>

              <form onSubmit={handleSubmit}>
                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-1">Team 1 ID</label>
                  <input
                    type="text"
                    value={formData.team1_id}
                    onChange={(e) => setFormData({...formData, team1_id: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>

                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-1">Team 2 ID</label>
                  <input
                    type="text"
                    value={formData.team2_id}
                    onChange={(e) => setFormData({...formData, team2_id: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>

                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-1">Venue ID</label>
                  <input
                    type="text"
                    value={formData.venue_id}
                    onChange={(e) => setFormData({...formData, venue_id: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>

                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-1">Match Date</label>
                  <input
                    type="date"
                    value={formData.match_date}
                    onChange={(e) => setFormData({...formData, match_date: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>

                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-1">Status</label>
                  <select
                    value={formData.status}
                    onChange={(e) => setFormData({...formData, status: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="scheduled">Scheduled</option>
                    <option value="completed">Completed</option>
                    <option value="cancelled">Cancelled</option>
                  </select>
                </div>

                <div className="flex justify-end space-x-3">
                  <button
                    type="button"
                    onClick={() => setShowModal(false)}
                    className="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded-md hover:bg-gray-200"
                  >
                    Cancel
                  </button>
                  <button
                    type="submit"
                    className="px-4 py-2 text-sm font-medium text-white bg-blue-600 rounded-md hover:bg-blue-700"
                  >
                    {editingMatch ? 'Update' : 'Create'}
                  </button>
                </div>
              </form>
            </div>
          </div>
        </div>
      )}
    </Layout>
  );
};

export default MatchesPage;