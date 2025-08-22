"use client";

import React from "react";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ChartOptions,
} from "chart.js";
import { Bar } from "react-chartjs-2";

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

interface TrendingJob {
  title: string;
  count: number;
  percent: number;
}

interface TrendingJobsBarChartProps {
  data: TrendingJob[];
  limit?: number;
}

const TrendingJobsBarChart: React.FC<TrendingJobsBarChartProps> = ({ 
  data, 
  limit = 10 
}) => {
  // Take top N jobs
  const topJobs = data.slice(0, limit);
  
  // Prepare chart data
  const chartData = {
    labels: topJobs.map(job => job.title),
    datasets: [
      {
        label: "Number of Positions",
        data: topJobs.map(job => job.count),
        backgroundColor: [
          "#3B82F6", // Blue
          "#10B981", // Green
          "#F59E0B", // Yellow
          "#EF4444", // Red
          "#8B5CF6", // Purple
          "#06B6D4", // Cyan
          "#F97316", // Orange
          "#84CC16", // Lime
          "#EC4899", // Pink
          "#6B7280", // Gray
        ],
        borderColor: [
          "#2563EB",
          "#059669",
          "#D97706",
          "#DC2626",
          "#7C3AED",
          "#0891B2",
          "#EA580C",
          "#65A30D",
          "#DB2777",
          "#4B5563",
        ],
        borderWidth: 1,
        borderRadius: 6,
        borderSkipped: false,
      },
    ],
  };

  const options: ChartOptions<'bar'> = {
    indexAxis: "y" as const,
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: false,
      },
      title: {
        display: false,
      },
      tooltip: {
        backgroundColor: "rgba(0, 0, 0, 0.8)",
        titleColor: "#ffffff",
        bodyColor: "#ffffff",
        borderColor: "rgba(255, 255, 255, 0.1)",
        borderWidth: 1,
        cornerRadius: 8,
        callbacks: {
          label: function (context: any): string {
            const job = topJobs[context.dataIndex];
            return `${job.count} positions (${job.percent}%)`;
          },
        },
      },
    },
    scales: {
      x: {
        beginAtZero: true,
        grid: {
          color: "rgba(0, 0, 0, 0.05)",
        },
        ticks: {
          color: "#6B7280",
          font: {
            size: 12,
          },
        },
      },
      y: {
        grid: {
          display: false,
        },
        ticks: {
          color: "#374151",
          font: {
            size: 12,
            weight: 500,
          },
          maxRotation: 0,
          callback: function (value: any, index: number): string {
            const label = (this as any).getLabelForValue(value);
            // Truncate long labels
            return label.length > 25 ? label.substring(0, 25) + "..." : label;
          },
        },
      },
    },
    layout: {
      padding: {
        left: 10,
        right: 10,
        top: 10,
        bottom: 10,
      },
    },
  };

  const totalJobs = data.reduce((sum, job) => sum + job.count, 0);

  return (
    <div className="bg-white rounded-3xl shadow-xl p-8">
      <div className="text-center mb-8">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Most In-Demand Job Titles
        </h2>
        <p className="text-gray-600">
          Top {limit} trending positions from {totalJobs.toLocaleString()} job postings
        </p>
      </div>

      <div className="relative h-96 mb-6">
        <Bar data={chartData} options={options} />
      </div>

      {/* Top 3 highlights */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-8">
        {topJobs.slice(0, 3).map((job, index) => (
          <div
            key={job.title}
            className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-xl p-4 border border-gray-200"
          >
            <div className="flex items-center justify-between mb-2">
              <span className="text-2xl font-bold text-gray-900">
                #{index + 1}
              </span>
              <span className="text-sm font-medium text-blue-600 bg-blue-100 px-2 py-1 rounded-full">
                {job.percent}%
              </span>
            </div>
            <h3 className="font-semibold text-gray-900 mb-1 text-sm">
              {job.title}
            </h3>
            <p className="text-gray-600 text-sm">
              {job.count} positions available
            </p>
          </div>
        ))}
      </div>

      {/* View all button */}
      <div className="text-center mt-6">
        <p className="text-sm text-gray-500">
          Showing top {limit} of {data.length} unique job categories
        </p>
      </div>
    </div>
  );
};

export default TrendingJobsBarChart;
