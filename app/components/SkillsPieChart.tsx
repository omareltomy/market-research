"use client";

import React from "react";
import { Doughnut } from "react-chartjs-2";

interface SkillData {
  skill: string;
  count: number;
  percent: number;
  category: string;
}

interface SkillsPieChartProps {
  skills: SkillData[];
  title: string;
  description: string;
  totalMentions: number;
  colors: string[];
  chartOptions: any;
}

const SkillsPieChart: React.FC<SkillsPieChartProps> = ({
  skills,
  title,
  description,
  totalMentions,
  colors,
  chartOptions,
}) => {
  const chartData = {
    labels: skills.slice(0, 10).map((skill) => skill.skill),
    datasets: [
      {
        data: skills.slice(0, 10).map((skill) => skill.count),
        backgroundColor: colors.slice(0, 10),
        borderWidth: 0,
        hoverBorderWidth: 2,
        hoverBorderColor: "#ffffff",
      },
    ],
  };

  const bgColor = title === "Soft Skills" ? "bg-blue-100" : "bg-green-100";
  const textColor =
    title === "Soft Skills" ? "text-blue-800" : "text-green-800";

  return (
    <div className="bg-white rounded-3xl shadow-xl p-8">
      <div className="text-center mb-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">{title}</h2>
        <p className="text-gray-600 mb-4">{description}</p>
        <div
          className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-medium ${bgColor} ${textColor}`}
        >
          {totalMentions.toLocaleString()} mentions
        </div>
      </div>

      <div className="h-80 w-full">
        <Doughnut data={chartData} options={chartOptions} />
      </div>
    </div>
  );
};

export default SkillsPieChart;


