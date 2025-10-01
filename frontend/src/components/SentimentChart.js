import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts';

const SentimentChart = ({ data }) => {
  const COLORS = {
    positive: '#10B981', // green
    negative: '#EF4444', // red
    neutral: '#6B7280'   // gray
  };

  const chartData = [
    { name: 'Positive', value: data.positive_posts, color: COLORS.positive },
    { name: 'Negative', value: data.negative_posts, color: COLORS.negative },
    { name: 'Neutral', value: data.neutral_posts, color: COLORS.neutral }
  ];

  return (
    <div className="bg-white p-6 rounded-lg shadow">
      <h3 className="text-lg font-semibold text-gray-900 mb-4">Sentiment Distribution</h3>
      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              data={chartData}
              cx="50%"
              cy="50%"
              labelLine={false}
              label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
              outerRadius={80}
              fill="#8884d8"
              dataKey="value"
            >
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.color} />
              ))}
            </Pie>
            <Tooltip />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default SentimentChart;









