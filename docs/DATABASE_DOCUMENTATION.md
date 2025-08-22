# Market Trends Database Documentation

## Overview
This database contains comprehensive job market analysis data from LinkedIn job postings in the UAE market. The data has been collected, normalized, and processed to provide insights into job trends, skill demands, and market opportunities.

## Database Structure

```
database/
├── raw/                    # Original, unprocessed data
├── processed/              # Cleaned and normalized data
├── analytics/              # Derived insights and trends
└── schemas/                # Data structure definitions
```

## Data Pipeline Flow

1. **Raw Data Collection** → `database/raw/`
2. **Data Cleaning & Normalization** → `database/processed/`
3. **Analytics & Insights Generation** → `database/analytics/`
4. **Frontend Data Consumption** → React Dashboard

## Data Files Description

### Raw Data
- **jobs_raw.json**: Original job postings from LinkedIn
- **companies_raw.json**: Company information and domains

### Processed Data
- **jobs_normalized.json**: Cleaned and standardized job records
- **job_titles_mapping.json**: Title normalization mappings
- **companies_clean.json**: Processed company data

### Analytics
- **skills_trends.json**: Skill demand analysis (soft/hard skills)
- **trending_jobs.json**: Top trending job titles
- **market_insights.json**: Aggregated market statistics

## Data Schema

### Job Record Schema
```json
{
  "id": "string",
  "company_name": "string",
  "job_title": "string",
  "normalized_title": "string",
  "location": "string",
  "company_domain": "string",
  "linkedin_url": "string",
  "posted_date": "ISO 8601 date",
  "job_description": "string",
  "skills_extracted": ["array of strings"],
  "seniority_level": "string",
  "job_function": "string",
  "created_at": "ISO 8601 timestamp",
  "updated_at": "ISO 8601 timestamp"
}
```

### Skills Schema
```json
{
  "skill": "string",
  "count": "number",
  "percent": "number",
  "category": "soft|hard",
  "trend": "up|down|stable",
  "related_skills": ["array of strings"]
}
```

### Trending Jobs Schema
```json
{
  "title": "string",
  "count": "number",
  "percent": "number",
  "growth_rate": "number",
  "avg_salary_range": "string",
  "top_companies": ["array of strings"]
}
```

## Data Quality Standards

### Data Validation Rules
1. **Required Fields**: All job records must have company_name, job_title, location
2. **Date Format**: All dates must be in ISO 8601 format
3. **URL Validation**: LinkedIn URLs must be valid and accessible
4. **Text Cleaning**: Job descriptions must be cleaned of HTML/special characters
5. **Skill Extraction**: Skills must be validated against master skill taxonomy

### Data Integrity Checks
- No duplicate job postings (based on LinkedIn URL)
- Company domains must be valid and reachable
- Job titles must be properly normalized
- Skills must be categorized correctly (soft/hard)

## Processing Scripts

### Core Scripts
- `normalize_jobs.py`: Job title normalization and standardization
- `extract_skills.py`: Skill extraction from job descriptions
- `generate_trends.py`: Trending jobs and market insights
- `validate_data.py`: Data quality validation and checks

### Automation
- `run_full_pipeline.py`: Complete data processing pipeline
- `update_dashboard_data.py`: Generate frontend-ready data files

## Performance Metrics

### Current Dataset Statistics
- **Total Job Records**: 583
- **Unique Companies**: ~150
- **Unique Normalized Titles**: 370
- **Skills Identified**: 116 (22 soft + 94 hard)
- **Data Collection Period**: May 2025
- **Last Updated**: August 2025

### Processing Performance
- **Normalization Speed**: ~1000 records/second
- **Skill Extraction**: ~500 records/second
- **Analytics Generation**: ~5000 records/second

## API Endpoints (Future)

### Planned REST API
```
GET /api/jobs              # List all jobs with filtering
GET /api/jobs/{id}         # Get specific job details
GET /api/skills/trending   # Get trending skills
GET /api/companies/stats   # Company hiring statistics
GET /api/analytics/market  # Market insights
```

## Backup & Recovery

### Backup Strategy
- **Daily**: Automated backup of processed data
- **Weekly**: Full database backup including raw data
- **Monthly**: Archive old data versions

### Recovery Procedures
1. Restore from latest backup
2. Validate data integrity
3. Regenerate analytics if needed
4. Update dashboard data

## Security & Privacy

### Data Protection
- No personal information stored (names, emails, phones)
- Company data limited to public information
- Job descriptions anonymized if needed

### Access Control
- Read-only access for analytics team
- Write access only for data engineers
- Admin access for database maintenance

## Monitoring & Alerts

### Health Checks
- Data freshness (alerts if > 7 days old)
- File size monitoring (alerts on unusual changes)
- Schema validation (alerts on structure changes)
- Processing job status monitoring

## Changelog

### Version 2.0 (August 2025)
- Implemented smart job title normalization
- Added comprehensive skill categorization
- Created trending jobs analytics
- Improved data validation pipeline

### Version 1.0 (May 2025)
- Initial data collection and basic processing
- Basic job title normalization
- Simple skill extraction

## Contact & Support

**Data Engineering Team**
- Primary Contact: [Team Lead]
- Email: data@company.com
- Documentation: /docs/
- Issue Tracker: /issues/
