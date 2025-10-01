import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Reddit API endpoints
export const redditAPI = {
  fetchSubreddit: (subreddit, limit = 100, analyzeSentiment = true) =>
    api.post(`/api/reddit/fetch-subreddit/${subreddit}`, {
      limit,
      analyze_sentiment: analyzeSentiment
    }),
  
  searchKeyword: (keyword, subreddit = null, limit = 100, analyzeSentiment = true) =>
    api.post('/api/reddit/search-keyword', {
      keyword,
      subreddit,
      limit,
      analyze_sentiment: analyzeSentiment
    }),
  
  getSubredditInfo: (subreddit) =>
    api.get(`/api/reddit/subreddit-info/${subreddit}`),
  
  getPosts: (subreddit = null, limit = 50) =>
    api.get('/api/reddit/posts', {
      params: { subreddit, limit }
    }),
  
  getComments: (subreddit = null, limit = 50) =>
    api.get('/api/reddit/comments', {
      params: { subreddit, limit }
    }),
  
  getSessions: (limit = 20) =>
    api.get('/api/reddit/sessions', {
      params: { limit }
    })
};

// Sentiment API endpoints
export const sentimentAPI = {
  getStats: (subreddit = null) =>
    api.get('/api/sentiment/stats', {
      params: { subreddit }
    }),
  
  getTrend: (subreddit = null, days = 7) =>
    api.get('/api/sentiment/trend', {
      params: { subreddit, days }
    }),
  
  analyzeText: (text) =>
    api.post('/api/sentiment/analyze-text', { text })
};

// Dashboard API endpoints
export const dashboardAPI = {
  getData: (subreddit = null) =>
    api.get('/api/dashboard/data', {
      params: { subreddit }
    }),
  
  getSubreddits: () =>
    api.get('/api/dashboard/subreddits')
};

export default api;









