import React, { useState, useEffect } from 'react';
import Layout from '../components/Layout';
import { PointsTable } from '../types';

const PointsTablePage: React.FC = () => {
  const [pointsTable, setPointsTable] = useState<PointsTable[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchPointsTable();
  }, []);

  const fetchPointsTable = async () => {
    try {
      // In a real app, this would be an actual API call
      // const response = await fetch('/api/points-table');
      // const data = await response.json();

      // Mock data for demonstration
      const mockPointsTable: PointsTable[] = [
        {
          id: '1',
          team_id: '1',
          matches_played: 5,
          wins: 3,
          losses: 2,
          points: 6,
          created_at: '2023-01-01T00:00:00Z',
          updated_at: '2023-01-01T00:00:00Z'
        },
        {
          id: '2',
          team_id: '2',
          matches_played: 5,
          wins: 2,
          losses: 3,
          points: 4,
          created_at: '2023-01-01T00:00:00Z',
          updated_at: '2023-01-01T00:00:00Z'
        }
      ];

      setPointsTable(mockPointsTable);
      setLoading(false);
    } catch (err) {
      setError('Failed to fetch points table');
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <Layout title="Points Table">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
        </div>
      </Layout>
    );
  }

  if (error) {
    return (
      <Layout title="Points Table">
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative" role="alert">
          <strong className="font-bold">Error! </strong>
          <span className="block sm:inline">{error}</span>
        </div>
      </Layout>
    );
  }

  return (
    <Layout title="Points Table">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">Points Table</h1>

        <div className="bg-white shadow rounded-lg overflow-hidden">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Team ID</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Matches Played</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Wins</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Losses</th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Points</th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {pointsTable.map((entry) => (
                <tr key={entry.id}>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{entry.team_id}</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{entry.matches_played}</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{entry.wins}</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{entry.losses}</td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-blue-100 text-blue-800">
                      {entry.points}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </Layout>
  );
};

export default PointsTablePage;