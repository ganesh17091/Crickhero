import React from 'react';
import Layout from '../../components/Layout';
import { useAuth } from '../../hooks/useAuth';

const AdminDashboard: React.FC = () => {
  const { isAuthenticated, loading } = useAuth();

  if (loading) {
    return (
      <Layout title="Admin Dashboard">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
        </div>
      </Layout>
    );
  }

  if (!isAuthenticated) {
    // Redirect to login page
    window.location.href = '/auth/login';
    return null;
  }

  return (
    <Layout title="Admin Dashboard">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">Admin Dashboard</h1>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
          <div className="bg-white shadow rounded-lg p-6">
            <h2 className="text-xl font-semibold text-gray-800">Teams</h2>
            <p className="mt-2 text-gray-600">Manage cricket teams and their details</p>
            <a
              href="/teams"
              className="mt-4 inline-block bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
            >
              View Teams
            </a>
          </div>

          <div className="bg-white shadow rounded-lg p-6">
            <h2 className="text-xl font-semibold text-gray-800">Players</h2>
            <p className="mt-2 text-gray-600">Manage player profiles and statistics</p>
            <a
              href="/players"
              className="mt-4 inline-block bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
            >
              View Players
            </a>
          </div>

          <div className="bg-white shadow rounded-lg p-6">
            <h2 className="text-xl font-semibold text-gray-800">Venues</h2>
            <p className="mt-2 text-gray-600">Manage cricket venues and facilities</p>
            <a
              href="/venues"
              className="mt-4 inline-block bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
            >
              View Venues
            </a>
          </div>

          <div className="bg-white shadow rounded-lg p-6">
            <h2 className="text-xl font-semibold text-gray-800">Tournaments</h2>
            <p className="mt-2 text-gray-600">Manage cricket tournaments and events</p>
            <a
              href="/tournaments"
              className="mt-4 inline-block bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
            >
              View Tournaments
            </a>
          </div>

          <div className="bg-white shadow rounded-lg p-6">
            <h2 className="text-xl font-semibold text-gray-800">Matches</h2>
            <p className="mt-2 text-gray-600">Manage match schedules and results</p>
            <a
              href="/matches"
              className="mt-4 inline-block bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
            >
              View Matches
            </a>
          </div>

          <div className="bg-white shadow rounded-lg p-6">
            <h2 className="text-xl font-semibold text-gray-800">Points Table</h2>
            <p className="mt-2 text-gray-600">View and manage points table</p>
            <a
              href="/points-table"
              className="mt-4 inline-block bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
            >
              View Points Table
            </a>
          </div>
        </div>

        <div className="bg-white shadow rounded-lg p-6">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">Quick Actions</h2>
          <div className="flex flex-wrap gap-4">
            <button className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700 transition">
              Add New Team
            </button>
            <button className="bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700 transition">
              Add New Player
            </button>
            <button className="bg-yellow-600 text-white px-4 py-2 rounded hover:bg-yellow-700 transition">
              Schedule Match
            </button>
            <button className="bg-red-600 text-white px-4 py-2 rounded hover:bg-red-700 transition">
              Create Tournament
            </button>
          </div>
        </div>
      </div>
    </Layout>
  );
};

export default AdminDashboard;