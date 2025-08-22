import Navbar from "./components/Navbar";
import SkillsDashboard from "./components/SkillsDashboard";
import TrendingJobsBarChart from "./components/TrendingJobsBarChart";
import MarketInsightsDashboard from "./components/MarketInsightsDashboard";
import skillsData from "../database/analytics/skills_trends.json";
import trendingJobsData from "../database/analytics/trending_jobs.json";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 via-blue-50 to-indigo-50">
      <Navbar />
      
      <main className="max-w-7xl mx-auto px-6 sm:px-8 lg:px-12 py-12">
        {/* Header Section */}
        <div className="text-center mb-20">
          <h1 className="text-5xl font-bold mb-6 bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
            Market Trends Dashboard
          </h1>
          <p className="text-xl text-gray-600 max-w-4xl mx-auto leading-relaxed">
            Comprehensive analysis of job market trends, skill demands, and career opportunities from {skillsData.length} skills and 583 normalized job postings
          </p>
        </div>

        {/* Content Sections with improved spacing */}
        <div className="space-y-20">
          <section id="skills" className="scroll-mt-20">
            <SkillsDashboard data={skillsData} />
          </section>

          <section id="trending" className="scroll-mt-20">
            <TrendingJobsBarChart data={trendingJobsData} />
          </section>

          <section id="insights" className="scroll-mt-20">
            <MarketInsightsDashboard data={trendingJobsData} />
          </section>
        </div>

        {/* Footer */}
        <footer className="mt-20 text-center py-8 border-t border-gray-200">
          <p className="text-gray-500 text-sm">
            Market Trends Dashboard • Data processed on {new Date().toLocaleDateString()} • 
            <span className="font-medium"> {skillsData.length} Skills</span> • 
            <span className="font-medium"> 583 Jobs</span>
          </p>
        </footer>
      </main>
    </div>
  );
}
