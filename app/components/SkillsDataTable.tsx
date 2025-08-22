"use client";

import React, { useState } from "react";

interface SkillData {
  skill: string;
  count: number;
  percent: number;
  category: string;
}

interface SkillsDataTableProps {
  skills: SkillData[];
  title: string;
  isSoftSkills?: boolean;
  maxVisibleRows?: number;
}

const SkillsDataTable: React.FC<SkillsDataTableProps> = ({
  skills,
  title,
  isSoftSkills = false,
  maxVisibleRows = 10,
}) => {
  const [showAll, setShowAll] = useState(false);
  
  const visibleSkills = showAll ? skills : skills.slice(0, maxVisibleRows);
  const hasMoreItems = skills.length > maxVisibleRows;

  const headerGradient = isSoftSkills
    ? "bg-gradient-to-r from-blue-50 to-blue-100"
    : "bg-gradient-to-r from-green-50 to-green-100";

  const rankGradient = isSoftSkills
    ? "bg-gradient-to-r from-blue-400 to-blue-600"
    : "bg-gradient-to-r from-green-400 to-green-600";

  const buttonColor = isSoftSkills
    ? "text-blue-600 hover:text-blue-800 hover:bg-blue-50"
    : "text-green-600 hover:text-green-800 hover:bg-green-50";

  return (
    <div className="flex flex-col h-full">
      <h3 className="text-lg font-semibold text-gray-800 mb-4 text-center">
        {title}
      </h3>
      <div className="flex-1 flex flex-col">
        <div className="overflow-hidden rounded-2xl border border-gray-100 flex-1">
          <table className="w-full">
            <thead className={headerGradient}>
              <tr>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-700">
                  Rank
                </th>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-700">
                  Skill
                </th>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-700">
                  Count
                </th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {visibleSkills.map((skill, index) => (
                <tr
                  key={skill.skill}
                  className="hover:bg-gray-50 transition-colors duration-150"
                >
                  <td className="py-3 px-4">
                    <span
                      className={`inline-flex items-center justify-center w-6 h-6 rounded-full text-xs font-semibold ${
                        index < 3
                          ? `${rankGradient} text-white`
                          : "bg-gray-100 text-gray-700"
                      }`}
                    >
                      {index + 1}
                    </span>
                  </td>
                  <td className="py-3 px-4">
                    <span className="text-sm font-medium text-gray-900 capitalize">
                      {skill.skill}
                    </span>
                  </td>
                  <td className="py-3 px-4">
                    <span className="text-sm text-gray-600 font-mono">
                      {skill.count.toLocaleString()}
                    </span>
                  </td>
                </tr>
              ))}
              {/* Fill empty rows to maintain equal height */}
              {!showAll && Array.from({ length: Math.max(0, maxVisibleRows - visibleSkills.length) }).map((_, index) => (
                <tr key={`empty-${index}`} className="h-12">
                  <td colSpan={3} className="py-3 px-4"></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        
        {/* Show More/Less Button */}
        {hasMoreItems && (
          <div className="mt-4 text-center">
            <button
              onClick={() => setShowAll(!showAll)}
              className={`inline-flex items-center px-4 py-2 text-sm font-medium rounded-lg transition-colors duration-200 ${buttonColor} border border-current`}
            >
              {showAll ? (
                <>
                  <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 15l7-7 7 7" />
                  </svg>
                  Show Less
                </>
              ) : (
                <>
                  <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
                  </svg>
                  Show More ({skills.length - maxVisibleRows} more)
                </>
              )}
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default SkillsDataTable;


