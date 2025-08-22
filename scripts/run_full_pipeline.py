#!/usr/bin/env python3
"""
Master Data Processing Pipeline
Executes the complete data processing workflow for Market Trends database.
"""

import os
import sys
import json
import time
import logging
from pathlib import Path
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('pipeline.log')
    ]
)

logger = logging.getLogger(__name__)

class MarketTrendsPipeline:
    def __init__(self, base_dir=None):
        self.base_dir = Path(base_dir) if base_dir else Path(__file__).parent.parent
        self.start_time = time.time()
        
    def validate_input_files(self):
        """Validate that required input files exist."""
        required_files = [
            'database/raw/jobs_raw.json',
            'database/processed/job_titles_mapping.json'
        ]
        
        for file_path in required_files:
            full_path = self.base_dir / file_path
            if not full_path.exists():
                raise FileNotFoundError(f"Required file not found: {file_path}")
        
        logger.info("✅ Input file validation passed")
    
    def run_normalization(self):
        """Execute job title normalization."""
        logger.info("🔄 Starting job title normalization...")
        
        script_path = self.base_dir / 'scripts' / 'smart_normalizer.py'
        exit_code = os.system(f'python "{script_path}"')
        
        if exit_code != 0:
            raise RuntimeError("Normalization failed")
        
        logger.info("✅ Job title normalization completed")
    
    def generate_analytics(self):
        """Generate analytics and trending data."""
        logger.info("🔄 Generating analytics...")
        
        # Generate trending jobs
        script_path = self.base_dir / 'scripts' / 'generate_trending_jobs.py'
        exit_code = os.system(f'python "{script_path}"')
        
        if exit_code != 0:
            raise RuntimeError("Analytics generation failed")
        
        logger.info("✅ Analytics generation completed")
    
    def validate_output_files(self):
        """Validate that output files were created successfully."""
        expected_files = [
            'database/processed/jobs_normalized.json',
            'database/analytics/trending_jobs.json',
            'database/analytics/skills_trends.json'
        ]
        
        for file_path in expected_files:
            full_path = self.base_dir / file_path
            if not full_path.exists():
                raise FileNotFoundError(f"Expected output file not found: {file_path}")
            
            # Check file is not empty
            if full_path.stat().st_size == 0:
                raise ValueError(f"Output file is empty: {file_path}")
        
        logger.info("✅ Output file validation passed")
    
    def generate_metadata(self):
        """Generate metadata about the processing run."""
        metadata = {
            "pipeline_version": "2.0",
            "processed_at": datetime.now().isoformat(),
            "processing_time_seconds": round(time.time() - self.start_time, 2),
            "input_files": {
                "jobs_raw": str(self.base_dir / 'database/raw/jobs_raw.json'),
                "mapping": str(self.base_dir / 'database/processed/job_titles_mapping.json')
            },
            "output_files": {
                "jobs_normalized": str(self.base_dir / 'database/processed/jobs_normalized.json'),
                "trending_jobs": str(self.base_dir / 'database/analytics/trending_jobs.json'),
                "skills_trends": str(self.base_dir / 'database/analytics/skills_trends.json')
            }
        }
        
        # Add file sizes
        for category, files in metadata["output_files"].items():
            if isinstance(files, str):
                files = [files]
            elif isinstance(files, dict):
                files = files.values()
            
            for file_path in files:
                if os.path.exists(file_path):
                    size_kb = round(os.path.getsize(file_path) / 1024, 2)
                    metadata[f"{category}_size_kb"] = size_kb
        
        # Save metadata
        metadata_path = self.base_dir / 'database' / 'pipeline_metadata.json'
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✅ Metadata saved to {metadata_path}")
        return metadata
    
    def run(self):
        """Execute the complete pipeline."""
        try:
            logger.info("🚀 Starting Market Trends Data Pipeline")
            
            # Step 1: Validate inputs
            self.validate_input_files()
            
            # Step 2: Run normalization
            self.run_normalization()
            
            # Step 3: Generate analytics
            self.generate_analytics()
            
            # Step 4: Validate outputs
            self.validate_output_files()
            
            # Step 5: Generate metadata
            metadata = self.generate_metadata()
            
            total_time = round(time.time() - self.start_time, 2)
            logger.info(f"🎉 Pipeline completed successfully in {total_time} seconds")
            
            return metadata
            
        except Exception as e:
            logger.error(f"❌ Pipeline failed: {str(e)}")
            raise

def main():
    """Main entry point."""
    try:
        pipeline = MarketTrendsPipeline()
        result = pipeline.run()
        print(f"\n✅ Pipeline completed successfully!")
        print(f"⏱️  Processing time: {result['processing_time_seconds']} seconds")
        print(f"📅 Processed at: {result['processed_at']}")
        
    except Exception as e:
        print(f"\n❌ Pipeline failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
