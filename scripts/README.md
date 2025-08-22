# Market Trends Processing Scripts

This directory contains all the data processing and analysis scripts for the Market Trends database.

## Core Processing Scripts

### 1. Data Normalization
- **`smart_normalizer.py`** - Advanced job title normalization with pattern recognition

### 2. Analytics Generation
- **`generate_trending_jobs.py`** - Generate trending jobs analytics
- **`update_trends.py`** - Update all trend analytics and insights

### 3. Pipeline Management
- **`run_full_pipeline.py`** - Complete automated data processing pipeline

### 4. Testing & Validation
- **`test_normalizer.py`** - Unit tests for smart normalization functions

## Script Usage

### Running Data Normalization
```bash
# Smart normalization (production-ready)
python scripts/smart_normalizer.py

# Or use the complete pipeline
python scripts/run_full_pipeline.py
```

### Generating Analytics
```bash
# Generate trending jobs data
python scripts/generate_trending_jobs.py

# Update all trends and analytics
python scripts/update_trends.py
```

### Running Tests
```bash
# Test smart normalization functions
python scripts/test_normalizer.py
```

## Data Flow

```
Raw Data (database/raw/) 
    ↓
Smart Normalizer (smart_normalizer.py)
    ↓
Processed Data (database/processed/)
    ↓
Analytics Generator (generate_trending_jobs.py)
    ↓
Analytics Data (database/analytics/)
    ↓
Frontend Dashboard
```

## Configuration

Most scripts use configuration files and data mappings from:
- `database/processed/job_titles_mapping.json` - Title normalization rules
- `database/schemas/` - Data validation schemas

## Dependencies

Required Python packages:
```
json
re
collections
datetime
pathlib
```

## Output Files

Each script generates specific output files:

- **smart_normalizer.py** → `database/processed/jobs_normalized.json`
- **generate_trending_jobs.py** → `database/analytics/trending_jobs.json`
- **update_trends.py** → Updates multiple analytics files

## Logging

All scripts log their activities to console. For production deployment, consider adding file logging.

## Error Handling

Scripts include basic error handling for:
- File not found errors
- JSON parsing errors
- Data validation errors
- Permission errors

## Performance

### Processing Times (approximate)
- Normalization: ~1-2 seconds for 583 records
- Analytics generation: ~0.5 seconds
- Full pipeline: ~3-5 seconds

### Memory Usage
- Peak memory usage: ~50MB for full dataset
- Recommended minimum RAM: 512MB

## Maintenance

### Regular Tasks
1. Run normalization after new data ingestion
2. Update analytics daily or weekly
3. Validate output data quality
4. Monitor processing performance

### Troubleshooting
1. Check file permissions if scripts fail
2. Verify input data format matches expected schema
3. Ensure all dependencies are installed
4. Check available disk space for output files
