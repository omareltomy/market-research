#!/usr/bin/env python3
"""
Quick utility to regenerate trending jobs data
Run this whenever you update the normalized jobs data
"""

import json
import os
from collections import Counter

def main():
    print("🔄 Regenerating trending jobs data...")
    
    # Check if normalized data exists
    if not os.path.exists('smart_normalized_jobs.json'):
        print("❌ Error: smart_normalized_jobs.json not found!")
        print("   Run 'python smart_normalizer.py' first.")
        return
    
    # Load normalized data
    try:
        with open('smart_normalized_jobs.json', 'r', encoding='utf-8') as f:
            jobs = json.load(f)
        print(f"✅ Loaded {len(jobs)} job records")
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return
    
    # Count normalized job titles
    job_title_counts = Counter([job['Normalized Job Title'] for job in jobs])
    
    # Get top 20 trending job titles
    trending_jobs = [
        {
            'title': title,
            'count': count,
            'percent': round((count / len(jobs)) * 100, 1)
        }
        for title, count in job_title_counts.most_common(20)
    ]
    
    # Save to file for the frontend
    try:
        with open('trending-jobs.json', 'w', encoding='utf-8') as f:
            json.dump(trending_jobs, f, indent=2, ensure_ascii=False)
        print(f"💾 Saved trending-jobs.json with {len(trending_jobs)} categories")
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        return
    
    # Show summary
    total_jobs = len(jobs)
    total_categories = len(job_title_counts)
    reduction = ((total_jobs - total_categories) / total_jobs * 100)
    
    print(f"\n📊 SUMMARY:")
    print(f"   Total jobs: {total_jobs}")
    print(f"   Unique categories: {total_categories}")
    print(f"   Reduction: {reduction:.1f}%")
    
    print(f"\n🏆 TOP 10 TRENDING JOB TITLES:")
    for i, job in enumerate(trending_jobs[:10], 1):
        print(f"   {i:2d}. {job['title']:<35} ({job['count']:2d} jobs, {job['percent']}%)")
    
    print(f"\n✅ Ready for frontend! Run 'npm run dev' to see the updated dashboard.")

if __name__ == "__main__":
    main()
