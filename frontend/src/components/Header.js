import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { BarChart3, Search } from 'lucide-react';

const Header = () => {
  const location = useLocation();

  return (
    <header className="bg-white shadow-sm border-b">
      <div className="container mx-auto px-4">
        <div className="flex items-center justify-between h-16">
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-2">
              <div className="w-8 h-8 bg-reddit-orange rounded-full flex items-center justify-center">
                <span className="text-white font-bold text-sm">R</span>
              </div>
              <h1 className="text-xl font-bold text-gray-900">
                Reddit Sentiment Analysis
              </h1>
            </div>
          </div>
          
          <nav className="flex space-x-8">
            <Link
              to="/"
              className={`flex items-center space-x-2 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                location.pathname === '/'
                  ? 'bg-reddit-orange text-white'
                  : 'text-gray-700 hover:text-reddit-orange hover:bg-gray-100'
              }`}
            >
              <BarChart3 size={16} />
              <span>Dashboard</span>
            </Link>
            
            <Link
              to="/analysis"
              className={`flex items-center space-x-2 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                location.pathname === '/analysis'
                  ? 'bg-reddit-orange text-white'
                  : 'text-gray-700 hover:text-reddit-orange hover:bg-gray-100'
              }`}
            >
              <Search size={16} />
              <span>Analysis</span>
            </Link>
          </nav>
        </div>
      </div>
    </header>
  );
};

export default Header;









