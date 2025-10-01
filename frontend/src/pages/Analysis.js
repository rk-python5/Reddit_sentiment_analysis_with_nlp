import React, { useState } from 'react';
import { redditAPI, sentimentAPI } from '../services/api';
import { Search, BarChart3, Loader2 } from 'lucide-react';
import toast from 'react-hot-toast';

const Analysis = () => {
  const [searchType, setSearchType] = useState('subreddit');
  const [searchQuery, setSearchQuery] = useState('');
  const [subreddit, setSubreddit] = useState('');
  const [limit, setLimit] = useState(100);
  const [analyzing, setAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [textAnalysis, setTextAnalysis] = useState('');
  const [textResult, setTextResult] = useState(null);

  const handleAnalysis = async (e) => {
    e.preventDefault();
    
    if (!searchQuery.trim()) {
      toast.error('Please enter a search query');
      return;
    }

    try {
      setAnalyzing(true);
      let response;

      if (searchType === 'subreddit') {
        response = await redditAPI.fetchSubreddit(searchQuery, limit, true);
      } else {
        response = await redditAPI.searchKeyword(searchQuery, subreddit || null, limit, true);
      }

      setAnalysisResult(response.data);
      toast.success(response.data.message);
    } catch (error) {
      console.error('Analysis error:', error);
      toast.error('Failed to start analysis. Please check your Reddit API credentials.');
    } finally {
      setAnalyzing(false);
    }
  };

  const handleTextAnalysis = async (e) => {
    e.preventDefault();
    
    if (!textAnalysis.trim()) {
      toast.error('Please enter some text to analyze');
      return;
    }

    try {
      const response = await sentimentAPI.analyzeText(textAnalysis);
      setTextResult(response.data);
      toast.success('Text analyzed successfully');
    } catch (error) {
      console.error('Text analysis error:', error);
      toast.error('Failed to analyze text');
    }
  };

  const getSentimentColor = (sentiment) => {
    switch (sentiment) {
      case 'positive':
        return 'text-green-600 bg-green-100';
      case 'negative':
        return 'text-red-600 bg-red-100';
      case 'neutral':
        return 'text-gray-600 bg-gray-100';
      default:
        return 'text-gray-600 bg-gray-100';
    }
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Analysis</h1>
        <p className="mt-2 text-gray-600">
          Analyze Reddit posts and comments for sentiment
        </p>
      </div>

      {/* Reddit Analysis Form */}
      <div className="bg-white p-6 rounded-lg shadow">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Reddit Data Analysis</h2>
        
        <form onSubmit={handleAnalysis} className="space-y-4">
          {/* Search Type */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Analysis Type
            </label>
            <div className="flex space-x-4">
              <label className="flex items-center">
                <input
                  type="radio"
                  value="subreddit"
                  checked={searchType === 'subreddit'}
                  onChange={(e) => setSearchType(e.target.value)}
                  className="mr-2"
                />
                Subreddit
              </label>
              <label className="flex items-center">
                <input
                  type="radio"
                  value="keyword"
                  checked={searchType === 'keyword'}
                  onChange={(e) => setSearchType(e.target.value)}
                  className="mr-2"
                />
                Keyword Search
              </label>
            </div>
          </div>

          {/* Search Query */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              {searchType === 'subreddit' ? 'Subreddit Name' : 'Keyword'}
            </label>
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder={searchType === 'subreddit' ? 'e.g., python, technology' : 'e.g., machine learning, AI'}
              className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-reddit-orange focus:border-reddit-orange"
            />
          </div>

          {/* Subreddit Filter (for keyword search) */}
          {searchType === 'keyword' && (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Subreddit Filter (optional)
              </label>
              <input
                type="text"
                value={subreddit}
                onChange={(e) => setSubreddit(e.target.value)}
                placeholder="e.g., python, technology"
                className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-reddit-orange focus:border-reddit-orange"
              />
            </div>
          )}

          {/* Limit */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Number of Posts
            </label>
            <select
              value={limit}
              onChange={(e) => setLimit(parseInt(e.target.value))}
              className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-reddit-orange focus:border-reddit-orange"
            >
              <option value={50}>50 posts</option>
              <option value={100}>100 posts</option>
              <option value={200}>200 posts</option>
              <option value={500}>500 posts</option>
            </select>
          </div>

          {/* Submit Button */}
          <button
            type="submit"
            disabled={analyzing}
            className="w-full flex items-center justify-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-reddit-orange hover:bg-reddit-blue focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-reddit-orange disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {analyzing ? (
              <>
                <Loader2 className="animate-spin h-4 w-4 mr-2" />
                Analyzing...
              </>
            ) : (
              <>
                <BarChart3 className="h-4 w-4 mr-2" />
                Start Analysis
              </>
            )}
          </button>
        </form>

        {/* Analysis Result */}
        {analysisResult && (
          <div className="mt-6 p-4 bg-green-50 border border-green-200 rounded-md">
            <h3 className="text-sm font-medium text-green-800">Analysis Started</h3>
            <p className="mt-1 text-sm text-green-700">{analysisResult.message}</p>
            <p className="mt-1 text-sm text-green-600">
              Session ID: {analysisResult.session_id} | Posts: {analysisResult.posts_count}
            </p>
          </div>
        )}
      </div>

      {/* Text Analysis Form */}
      <div className="bg-white p-6 rounded-lg shadow">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Quick Text Analysis</h2>
        
        <form onSubmit={handleTextAnalysis} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Enter text to analyze
            </label>
            <textarea
              value={textAnalysis}
              onChange={(e) => setTextAnalysis(e.target.value)}
              placeholder="Enter any text to analyze its sentiment..."
              rows={4}
              className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-reddit-orange focus:border-reddit-orange"
            />
          </div>

          <button
            type="submit"
            className="w-full flex items-center justify-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-reddit-blue hover:bg-reddit-orange focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-reddit-blue"
          >
            <Search className="h-4 w-4 mr-2" />
            Analyze Text
          </button>
        </form>

        {/* Text Analysis Result */}
        {textResult && (
          <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-md">
            <h3 className="text-sm font-medium text-blue-800">Analysis Result</h3>
            <div className="mt-2 space-y-2">
              <p className="text-sm text-blue-700">
                <strong>Text:</strong> {textResult.text}
              </p>
              <div className="flex items-center space-x-4">
                <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${getSentimentColor(textResult.sentiment)}`}>
                  {textResult.sentiment}
                </span>
                <span className="text-sm text-blue-700">
                  Confidence: {(textResult.confidence_score * 100).toFixed(1)}%
                </span>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default Analysis;









