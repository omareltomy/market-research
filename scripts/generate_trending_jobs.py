import json
from collections import Counter

# Load normalized data
with open('smart_normalized_jobs.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Count normalized job titles
job_title_counts = Counter([job['Normalized Job Title'] for job in jobs])

# Get top trending job titles
trending_jobs = [
    {
        'title': title,
        'count': count,
        'percent': round((count / len(jobs)) * 100, 1)
    }
    for title, count in job_title_counts.most_common(20)
]

# Save to file for the frontend
with open('trending-jobs.json', 'w', encoding='utf-8') as f:
    json.dump(trending_jobs, f, indent=2, ensure_ascii=False)

print(f'📊 Generated trending jobs data: {len(trending_jobs)} categories')
print(f'Total jobs processed: {len(jobs)}')
print('\nTop 10 Trending Job Titles:')
for i, job in enumerate(trending_jobs[:10], 1):
    print(f'{i:2d}. {job["title"]:<35} ({job["count"]:2d} jobs, {job["percent"]}%)')
