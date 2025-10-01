import React, { useState, useEffect, useCallback } from 'react';
import { dashboardAPI } from '../services/api';
import StatsCards from '../components/StatsCards';
import SentimentChart from '../components/SentimentChart';
import SentimentTrend from '../components/SentimentTrend';
import PostsTable from '../components/PostsTable';
import toast from 'react-hot-toast';

const Dashboard = () => {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedSubreddit, setSelectedSubreddit] = useState('');
  const [subreddits, setSubreddits] = useState([]);

  const fetchDashboardData = useCallback(async () => {
    try {
      setLoading(true);
      const response = await dashboardAPI.getData(selectedSubreddit || null);
      setDashboardData(response.data);
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
      toast.error('Failed to fetch dashboard data');
    } finally {
      setLoading(false);
    }
  }, [selectedSubreddit]);

  const fetchSubreddits = useCallback(async () => {
    try {
      const response = await dashboardAPI.getSubreddits();
      setSubreddits(response.data);
    } catch (error) {
      console.error('Error fetching subreddits:', error);
    }
  }, []);

  useEffect(() => {
    fetchDashboardData();
    fetchSubreddits();
  }, [fetchDashboardData, fetchSubreddits]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-reddit-orange"></div>
      </div>
    );
  }

  if (!dashboardData) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">No Data Available</h2>
        <p className="text-gray-600">Start analyzing Reddit posts to see sentiment data here.</p>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
          <p className="mt-2 text-gray-600">
            Reddit sentiment analysis overview
          </p>
        </div>
        
        {/* Subreddit Filter */}
        <div className="mt-4 sm:mt-0">
          <select
            value={selectedSubreddit}
            onChange={(e) => setSelectedSubreddit(e.target.value)}
            className="block w-full sm:w-64 px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-reddit-orange focus:border-reddit-orange"
          >
            <option value="">All Subreddits</option>
            {subreddits.map((subreddit) => (
              <option key={subreddit.name} value={subreddit.name}>
                r/{subreddit.name} ({subreddit.post_count} posts)
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Stats Cards */}
      <StatsCards stats={dashboardData.stats} />

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <SentimentChart data={dashboardData.stats} />
        <SentimentTrend data={dashboardData.sentiment_trend} />
      </div>

      {/* Recent Posts Table */}
      <PostsTable posts={dashboardData.recent_posts} />
    </div>
  );
};

export default Dashboard;