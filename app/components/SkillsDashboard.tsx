"use client";

import React, { useMemo } from "react";
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from "chart.js";
import DashboardStatsGrid from "./DashboardStatsGrid";
import SkillsPieChart from "./SkillsPieChart";
import SkillsDataTable from "./SkillsDataTable";
import {
  chartOptions,
  softSkillsColors,
  hardSkillsColors,
} from "./ChartConfiguration";

ChartJS.register(ArcElement, Tooltip, Legend);

interface SkillData {
  skill: string;
  count: number;
  percent: number;
  category: string;
}

interface SkillsDashboardProps {
  data: SkillData[];
}

const SkillsDashboard: React.FC<SkillsDashboardProps> = ({ data }) => {
  // Categorize skills using the category field from data
  const softSkills = useMemo(
    () => data.filter((skill) => skill.category === "soft"),
    [data]
  );

  const hardSkills = useMemo(
    () => data.filter((skill) => skill.category === "hard"),
    [data]
  );

  // Calculate totals
  const totalCount = 583; // Total job postings analyzed

  const softSkillsTotal = useMemo(
    () => softSkills.reduce((sum, skill) => sum + skill.count, 0),
    [softSkills]
  );

  const hardSkillsTotal = useMemo(
    () => hardSkills.reduce((sum, skill) => sum + skill.count, 0),
    [hardSkills]
  );

  // Calculate max visible rows to ensure equal table heights
  // Show all soft skills (22) and the same number of hard skills initially
  const softSkillsCount = softSkills.length;
  const hardSkillsCount = hardSkills.length;
  const maxVisibleRows = softSkillsCount; // Show all soft skills, and same number of hard skills

  return (
    <div className="max-w-7xl mx-auto">
      {/* Stats Grid */}
      <DashboardStatsGrid
        totalSkills={data.length}
        totalCount={totalCount}
        softSkillsCount={softSkills.length}
        hardSkillsCount={hardSkills.length}
      />

      {/* Dual Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-12">
        <SkillsPieChart
          skills={softSkills}
          title="Soft Skills"
          description="Top 10 interpersonal and behavioral competencies"
          totalMentions={softSkillsTotal}
          colors={softSkillsColors}
          chartOptions={chartOptions}
        />

        <SkillsPieChart
          skills={hardSkills}
          title="Hard Skills"
          description="Top 10 technical and specialized skills"
          totalMentions={hardSkillsTotal}
          colors={hardSkillsColors}
          chartOptions={chartOptions}
        />
      </div>

      {/* Top Skills Table */}
      <div className="bg-white rounded-3xl shadow-xl p-8">
        <div className="text-center mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-2">
            Top Skills by Category
          </h2>
          <p className="text-gray-600">
            Complete ranking of all skills per category
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-start">
          <SkillsDataTable
            skills={softSkills}
            title="Soft Skills Ranking"
            isSoftSkills={true}
            maxVisibleRows={maxVisibleRows}
          />

          <SkillsDataTable
            skills={hardSkills}
            title="Hard Skills Ranking"
            isSoftSkills={false}
            maxVisibleRows={maxVisibleRows}
          />
        </div>
      </div>
    </div>
  );
};

export default SkillsDashboard;
