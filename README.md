# 📊 Market Trends Dashboard

A comprehensive job market analysis dashboard built with Next.js and Python, providing insights into job trends, skill demands, and market opportunities in the UAE market.

## ✨ Features

### 🎯 **Skills Analysis**
- **Soft Skills vs Hard Skills**: Interactive pie charts showing the distribution of skill requirements
- **Top Skills Ranking**: Detailed tables with skill frequencies and percentages  
- **Skills Statistics**: Overview of skill demand across job postings

### 🔥 **Trending Job Titles**
- **Normalized Job Categories**: 551 unique job titles normalized into 370 clean categories
- **Interactive Bar Chart**: Top 10 most in-demand positions with counts and percentages
- **Top 3 Highlights**: Featured cards showing the most popular job categories

### 🧠 **Market Insights**
- **Category Breakdown**: Engineering, Sales, Management, and Senior-level position analysis
- **Hot Roles**: Detailed breakdown of trending engineering and business opportunities
- **Key Takeaways**: Data-driven insights about market trends and opportunities

### 🏗️ **Production-Ready Database Structure**
- **Organized Data Storage**: Raw → Processed → Analytics pipeline
- **Schema Validation**: JSON schemas for data integrity
- **Automated Processing**: Complete data pipeline scripts
- **Comprehensive Documentation**: Detailed database and API docs

## 🚀 Job Title Normalization

Our smart normalization system converts messy job titles into clean, comparable categories:

### ✅ **Perfect Developer Consolidation**
- **JavaScript Developer** → **Frontend Developer**
- **JS Developer** → **Frontend Developer** 
- **React Developer** → **Frontend Developer**
- **Frontend Web Developer** → **Frontend Developer**
- **Node.js/React.js/Angular Developer** → **Full Stack Developer**
- **Android Developer** → **Mobile Developer**

### 🏦 **Banking & Finance**
- **Personal Banking Advisor - Abu Dhabi** → **Personal Banker**
- **Senior Relationship Manager, Trade & Working Capital** → **Senior Relationship Manager**
- **Customer Care Advisor** → **Customer Service Representative**

### 📈 **Results**
- **32.8% reduction**: From 551 to 370 unique categories
- **Context preservation**: Maintains seniority levels and specializations
- **Intelligent grouping**: Similar roles mapped to consistent categories

## 📁 Project Structure

```
├── app/
│   ├── components/
│   │   ├── SkillsChart.tsx          # Original skills analysis
│   │   ├── TrendingJobsChart.tsx    # NEW: Trending jobs bar chart
│   │   ├── JobAnalytics.tsx         # NEW: Market insights component
│   │   ├── SkillChart.tsx           # Individual skill chart
│   │   ├── SkillsTable.tsx          # Skills ranking table
│   │   └── StatsGrid.tsx            # Statistics overview
│   ├── page.tsx                     # Main dashboard page
│   └── layout.tsx                   # App layout
├── data_with_desc.json              # Original job data
├── smart_normalized_jobs.json       # Normalized job data
├── trending-jobs.json               # Processed trending jobs data
├── skills-trends.json               # Skills analysis data
├── smart_normalizer.py              # Job title normalization engine
└── generate_trending_jobs.py        # Data processing script
```

## 🛠️ Technology Stack

- **Frontend**: Next.js 15, React 19, TypeScript
- **Styling**: Tailwind CSS 4
- **Charts**: Chart.js with react-chartjs-2
- **Data Processing**: Python with smart normalization algorithms

## 🎨 Design Features

- **Modern UI**: Clean, professional design with gradient backgrounds
- **Responsive**: Works perfectly on desktop, tablet, and mobile
- **Interactive Charts**: Hover effects, tooltips, and smooth animations
- **Accessibility**: Proper color contrast and screen reader support

## 🚀 Getting Started

### Prerequisites
- Node.js 18+ 
- Python 3.7+

### Installation

1. **Install dependencies**:
```bash
npm install
```

2. **Process job data** (if needed):
```bash
python smart_normalizer.py
python generate_trending_jobs.py
```

3. **Start development server**:
```bash
npm run dev
```

4. **Open browser**: Navigate to `http://localhost:3000`

## 📊 Data Sources

- **583 job postings** from various companies
- **551 unique job titles** normalized into **370 categories**
- **Skills extracted** from job descriptions and requirements
- **Real market data** from UAE job market

## 🎯 Use Cases

- **Job Market Analysis**: Understand demand for different roles
- **Career Planning**: Identify trending skills and positions
- **Recruitment Strategy**: Focus on high-demand categories
- **Salary Benchmarking**: Compare similar normalized roles
- **Skills Gap Analysis**: See what skills are most needed

## 📈 Key Insights

- **Engineering dominates**: 38+ positions (6.5% of market)
- **Sales opportunities**: Strong demand across all levels
- **Senior roles**: Significant market for experienced professionals
- **Tech specializations**: Clear distinction between Frontend, Backend, and Full Stack

## 🔧 Customization

### Add New Job Data
1. Update `data_with_desc.json` with new job postings
2. Run `python smart_normalizer.py` to normalize titles
3. Run `python generate_trending_jobs.py` to update trends
4. Restart the development server

### Modify Normalization Rules
Edit `smart_normalizer.py` to:
- Add new manual mappings
- Adjust specialization detection
- Modify seniority level extraction
- Update noise removal patterns

## 🏗️ Architecture

### Smart Normalization Engine
- **Manual Mappings**: High-quality rules for specific cases
- **Pattern Recognition**: Automatic seniority and function detection
- **Noise Removal**: Cleans location codes, company suffixes
- **Specialization Preservation**: Maintains important context

### Frontend Components
- **Modular Design**: Reusable chart and analytics components
- **Type Safety**: Full TypeScript implementation
- **Performance**: Optimized rendering with useMemo hooks
- **Responsive**: Mobile-first design approach

## 📝 License

This project is for educational and analysis purposes.

---

**Made with ❤️ for job market analysis** 🚀
