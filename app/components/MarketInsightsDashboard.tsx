"use client";

import React from "react";

interface TrendingJob {
  title: string;
  count: number;
  percent: number;
}

interface MarketInsightsDashboardProps {
  data: TrendingJob[];
}

const MarketInsightsDashboard: React.FC<MarketInsightsDashboardProps> = ({ data }) => {
  const totalJobs = data.reduce((sum, job) => sum + job.count, 0);
  
  // Calculate insights
  const engineeringJobs = data.filter(job => 
    job.title.toLowerCase().includes('engineer') || 
    job.title.toLowerCase().includes('developer') ||
    job.title.toLowerCase().includes('architect')
  );
  
  const salesJobs = data.filter(job => 
    job.title.toLowerCase().includes('sales')
  );
  
  const managementJobs = data.filter(job => 
    job.title.toLowerCase().includes('manager') ||
    job.title.toLowerCase().includes('director') ||
    job.title.toLowerCase().includes('vp') ||
    job.title.toLowerCase().includes('vice president')
  );

  const seniorJobs = data.filter(job => 
    job.title.toLowerCase().includes('senior')
  );

  const engineeringTotal = engineeringJobs.reduce((sum, job) => sum + job.count, 0);
  const salesTotal = salesJobs.reduce((sum, job) => sum + job.count, 0);
  const managementTotal = managementJobs.reduce((sum, job) => sum + job.count, 0);
  const seniorTotal = seniorJobs.reduce((sum, job) => sum + job.count, 0);

  const insights = [
    {
      title: "Engineering & Tech",
      count: engineeringTotal,
      percent: ((engineeringTotal / totalJobs) * 100).toFixed(1),
      icon: "⚙️",
      color: "bg-blue-500",
      bgColor: "bg-blue-50 border-blue-200",
      textColor: "text-blue-700"
    },
    {
      title: "Sales & Business Dev",
      count: salesTotal,
      percent: ((salesTotal / totalJobs) * 100).toFixed(1),
      icon: "📈",
      color: "bg-green-500",
      bgColor: "bg-green-50 border-green-200",
      textColor: "text-green-700"
    },
    {
      title: "Management Roles",
      count: managementTotal,
      percent: ((managementTotal / totalJobs) * 100).toFixed(1),
      icon: "👔",
      color: "bg-purple-500",
      bgColor: "bg-purple-50 border-purple-200",
      textColor: "text-purple-700"
    },
    {
      title: "Senior Positions",
      count: seniorTotal,
      percent: ((seniorTotal / totalJobs) * 100).toFixed(1),
      icon: "🏆",
      color: "bg-orange-500",
      bgColor: "bg-orange-50 border-orange-200",
      textColor: "text-orange-700"
    }
  ];

  return (
    <div className="bg-white rounded-3xl shadow-xl p-8">
      <div className="text-center mb-8">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Job Market Insights
        </h2>
        <p className="text-gray-600">
          Category breakdown from {totalJobs.toLocaleString()} normalized job postings
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {insights.map((insight, index) => (
          <div
            key={insight.title}
            className={`${insight.bgColor} border-2 rounded-xl p-6 hover:shadow-lg transition-shadow duration-300`}
          >
            <div className="flex items-center justify-between mb-4">
              <span className="text-2xl">{insight.icon}</span>
              <div className={`${insight.color} text-white px-3 py-1 rounded-full text-sm font-semibold`}>
                {insight.percent}%
              </div>
            </div>
            <h3 className={`font-bold text-lg ${insight.textColor} mb-2`}>
              {insight.title}
            </h3>
            <p className="text-gray-600 text-sm mb-2">
              {insight.count} positions
            </p>
            <div className={`w-full ${insight.color} h-2 rounded-full opacity-20`}></div>
          </div>
        ))}
      </div>

      {/* Top job categories breakdown */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div>
          <h3 className="text-lg font-semibold text-gray-900 mb-4">
            🔥 Hot Engineering Roles
          </h3>
          <div className="space-y-3">
            {engineeringJobs.slice(0, 5).map((job, index) => (
              <div key={job.title} className="flex items-center justify-between p-3 bg-blue-50 rounded-lg border border-blue-200">
                <span className="text-blue-900 font-medium text-sm">{job.title}</span>
                <span className="text-blue-700 font-semibold">{job.count}</span>
              </div>
            ))}
          </div>
        </div>

        <div>
          <h3 className="text-lg font-semibold text-gray-900 mb-4">
            💼 Business & Sales Opportunities
          </h3>
          <div className="space-y-3">
            {salesJobs.slice(0, 5).map((job, index) => (
              <div key={job.title} className="flex items-center justify-between p-3 bg-green-50 rounded-lg border border-green-200">
                <span className="text-green-900 font-medium text-sm">{job.title}</span>
                <span className="text-green-700 font-semibold">{job.count}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Key takeaways */}
      <div className="mt-8 p-6 bg-gradient-to-r from-indigo-50 to-purple-50 rounded-xl border border-indigo-200">
        <h3 className="text-lg font-semibold text-indigo-900 mb-3">
          📊 Key Market Takeaways
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm text-indigo-800">
          <div className="flex items-start">
            <span className="text-indigo-500 mr-2">•</span>
            <span>Engineering roles dominate the market with {engineeringTotal} positions ({((engineeringTotal / totalJobs) * 100).toFixed(1)}%)</span>
          </div>
          <div className="flex items-start">
            <span className="text-indigo-500 mr-2">•</span>
            <span>Sales opportunities are strong with {salesTotal} positions available</span>
          </div>
          <div className="flex items-start">
            <span className="text-indigo-500 mr-2">•</span>
            <span>Senior-level positions make up {((seniorTotal / totalJobs) * 100).toFixed(1)}% of all opportunities</span>
          </div>
          <div className="flex items-start">
            <span className="text-indigo-500 mr-2">•</span>
            <span>Management roles represent {((managementTotal / totalJobs) * 100).toFixed(1)}% of the market</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default MarketInsightsDashboard;
