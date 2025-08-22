#!/usr/bin/env python3
"""
Intelligent Job Title Normalizer
Combines manual mappings with pattern-based normalization rules
"""

import json
import re
from collections import Counter, defaultdict
from typing import Dict, List, Tuple

class SmartJobTitleNormalizer:
    def __init__(self):
        # Seniority levels (in order of hierarchy)
        self.seniority_levels = {
            'intern': ['intern', 'internship', 'trainee', 'graduate trainee'],
            'junior': ['junior', 'associate', 'assistant', 'entry level'],
            'senior': ['senior', 'lead', 'principal'],
            'manager': ['manager', 'team leader', 'team lead', 'shift leader', 'supervisor'],
            'director': ['director', 'head of', 'chief'],
            'vp': ['vice president', 'vp', 'avp', 'assistant vice president'],
            'executive': ['ceo', 'coo', 'cfo', 'cto', 'president']
        }
        
        # Core job functions
        self.job_functions = {
            'sales': ['sales', 'business development', 'bd', 'account manager', 'relationship manager'],
            'engineering': ['engineer', 'engineering', 'developer', 'programmer', 'technical', 'software'],
            'architecture': ['architect', 'solutions architect', 'software architect', 'platform'],
            'banking': ['banker', 'banking', 'financial advisor', 'credit', 'loan'],
            'finance': ['finance', 'financial', 'accounting', 'treasury', 'audit', 'risk'],
            'marketing': ['marketing', 'brand', 'digital marketing', 'campaign'],
            'operations': ['operations', 'operational', 'process', 'workflow'],
            'hr': ['hr', 'human resources', 'recruitment', 'talent'],
            'legal': ['legal', 'compliance', 'regulatory', 'counsel'],
            'customer_service': ['customer service', 'customer care', 'call center', 'support'],
            'product': ['product', 'product manager', 'product owner'],
            'data': ['data', 'analytics', 'analyst', 'research'],
            'design': ['design', 'designer', 'ux', 'ui', 'creative'],
            'hospitality': ['hospitality', 'hotel', 'restaurant', 'f&b', 'food', 'beverage'],
            'aviation': ['aviation', 'pilot', 'cabin crew', 'flight'],
            'technology': ['technology', 'it', 'tech', 'system'],
            'security': ['security', 'cybersecurity', 'infosec'],
            'network': ['network', 'networking', 'infrastructure']
        }
        
        # Specializations to preserve
        self.specializations = {
            'frontend': ['frontend', 'front-end', 'front end', 'ui', 'react', 'vue', 'angular'],
            'backend': ['backend', 'back-end', 'back end', 'api', 'server', 'database', 'node.js', 'nodejs'],
            'fullstack': ['fullstack', 'full-stack', 'full stack', 'node.js/react', 'react.js/angular'],
            'mobile': ['mobile', 'ios', 'android', 'react native', 'flutter'],
            'devops': ['devops', 'deployment', 'infrastructure', 'cloud'],
            'ecommerce': ['ecommerce', 'e-commerce', 'commerce'],
            'platform': ['platform', 'platforms'],
            'network': ['network', 'networking'],
            'security': ['security', 'cybersecurity'],
            'personal_banking': ['personal banking', 'personal banker', 'retail banking', 'consumer banking'],
            'corporate_banking': ['corporate banking', 'commercial banking', 'business banking'],
            'investment_banking': ['investment banking', 'capital markets', 'trading'],
            'digital': ['digital', 'online', 'e-commerce', 'web'],
            'trade': ['trade', 'trading', 'fx', 'foreign exchange'],
            'risk': ['risk', 'credit risk', 'operational risk'],
            'wealth': ['wealth', 'private banking', 'asset management']
        }
        
        # Noise patterns to remove
        self.noise_patterns = [
            r'\b(UAE|DXB|AUH|SHJ|AFR|VUQ|PFH)\b',  # Location codes
            r'\(.*?\)',  # Parentheses content
            r'\|.*',     # Pipe and everything after
            r'-\s*(Emirates NBD|ENBD|ADCB).*',  # Bank specific suffixes
            r'\s*-\s*Full time.*',  # Employment type
            r'\s*-\s*UAE National.*',  # Nationality requirements
            r'\s*-\s*Emiratized.*',  # Emiratization requirements
            r'\.\w+.*',  # Department codes after dots
            r'\s+', ' '  # Multiple spaces
        ]
        
        # Manual mappings for specific cases (your curated list)
        self.manual_mappings = {
            # Frontend/JavaScript Developer variations
            "JavaScript Developer": "Frontend Developer",
            "JS Developer": "Frontend Developer", 
            "React Developer": "Frontend Developer",
            "Frontend Web Developer": "Frontend Developer",
            "Front-end Developer": "Frontend Developer",
            "UI Developer": "Frontend Developer",
            "Software Engineer - Node.js/React.js/Angular (UAE National)": "Full Stack Developer",
            
            # Backend Developer variations
            "Node.js Developer": "Backend Developer",
            "Python Developer": "Backend Developer",
            "Java Developer": "Backend Developer",
            "API Developer": "Backend Developer",
            
            # Full Stack variations
            "Full Stack Developer": "Full Stack Developer",
            "Full-Stack Engineer": "Full Stack Developer",
            
            # Mobile Development
            "Android Developer": "Mobile Developer",
            "iOS Developer": "Mobile Developer",
            
            # Architecture & Senior Tech Roles
            "Solutions Architect": "Solutions Architect", 
            "Software Architect": "Solutions Architect",
            "Platform Engineer": "Platform Engineer",
            "Senior Software Engineer (eCommerce & Cloud Platforms)": "Senior Software Engineer",
            "Senior Software Engineer - UAEN": "Senior Software Engineer",
            "Technical Services Engineer - Propulsion": "Senior Engineer",
            "Senior Technology Engineer - Network": "Senior Network Engineer",
            "Technology Engineer - UAEN": "Software Engineer",
            
            # Banking & Finance specific roles (your existing mappings)
            "Personal Banker": "Personal Banker",
            "Banking Advisor": "Banking Advisor", 
            "Universal Banker": "Universal Banker",
            "Sales & Processing Associate": "Sales Associate",
            "Business Development officer - PL Sales-DBC PL Fulfillment.": "Sales Associate", 
            "Senior Associate Business Development. - TWC Partially Secured.": "Senior Sales Associate",
            "Area Sales Manager.Injaz - RBG - SME - Sales.Retail Banking Group": "Sales Manager",
            "Engineering Shift Leader|General Engineering (VUQ)": "Engineering Manager",
            "Personal Banking Advisor - Abu Dhabi Only": "Personal Banker",
            "Personal Banker - Abu Dhabi Only": "Personal Banker",
            "Personal Banker- Loan DST - DXB": "Personal Banker",
            "Senior Personal Banker- Loan DST - DXB": "Senior Personal Banker",
            "Universal Banker.RBU- Dubai Internet City.41.Retail Banking Group": "Universal Banker",
            "Customer Care Advisor - Abu Dhabi (UAE Nationals Only)": "Customer Service Representative",
            "Call Center Executive (Emiratized role) - Full time": "Customer Service Representative",
            "Senior Relationship Manager, Trade & Working Capital": "Senior Relationship Manager",
            "Relationship Manager Priority Banking - Abu Dhabi": "Relationship Manager",
            "Manager - Liquidity Murabaha Desk": "Finance Manager",
            "Assistant Manager – Product Control": "Assistant Finance Manager",
            "Director- Elite Banking": "Banking Director",
            "VP- Digital Banking - Emiratized Role": "VP Digital Banking",
            "AVP- Finance - Planning and Control (Asset Management)": "AVP Finance",
            "Specialist- Credit Control & Sanction": "Credit Specialist",
            "Technology Contracts Manager": "Contracts Manager",
        }
    
    def clean_title(self, title: str) -> str:
        """Clean job title by removing noise patterns"""
        cleaned = title.strip()
        
        # Apply noise removal patterns
        for pattern in self.noise_patterns:
            cleaned = re.sub(pattern, ' ', cleaned, flags=re.IGNORECASE)
        
        # Clean up extra spaces and punctuation
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        cleaned = re.sub(r'^[,\-\s]+|[,\-\s]+$', '', cleaned)
        
        return cleaned
    
    def extract_seniority(self, title: str) -> Tuple[str, str]:
        """Extract seniority level from title"""
        title_lower = title.lower()
        
        for level, keywords in self.seniority_levels.items():
            for keyword in keywords:
                if keyword in title_lower:
                    # Remove the keyword from title
                    remaining = re.sub(rf'\b{re.escape(keyword)}\b', '', title_lower, flags=re.IGNORECASE)
                    remaining = re.sub(r'\s+', ' ', remaining).strip()
                    return level, remaining
        
        return '', title_lower
    
    def extract_function(self, title: str) -> Tuple[str, str]:
        """Extract main job function from title"""
        title_lower = title.lower()
        
        for function, keywords in self.job_functions.items():
            for keyword in keywords:
                if keyword in title_lower:
                    return function, title_lower
        
        return 'other', title_lower
    
    def extract_specialization(self, title: str) -> str:
        """Extract specialization from title"""
        title_lower = title.lower()
        
        for spec, keywords in self.specializations.items():
            for keyword in keywords:
                if keyword in title_lower:
                    return spec
        
        return ''
    
    def normalize_single_title(self, title: str) -> str:
        """Normalize a single job title"""
        original_title = title
        
        # Check manual mappings first
        if title in self.manual_mappings:
            return self.manual_mappings[title]
        
        # Clean the title
        cleaned = self.clean_title(title)
        
        # Extract components
        seniority, remaining = self.extract_seniority(cleaned)
        function, _ = self.extract_function(remaining)
        specialization = self.extract_specialization(cleaned)
        
        # Build normalized title
        parts = []
        
        # Add seniority if present
        if seniority and seniority != '':
            if seniority == 'vp':
                parts.append('Vice President')
            elif seniority == 'executive':
                parts.append('Executive')
            else:
                parts.append(seniority.title())
        
        # Add main function
        if function == 'architecture':
            if 'solution' in cleaned.lower():
                parts.append('Solutions Architect')
            elif 'software' in cleaned.lower():
                parts.append('Software Architect')
            elif 'platform' in cleaned.lower():
                parts.append('Platform Architect')
            else:
                parts.append('Architect')
        elif function == 'sales':
            if specialization == 'digital':
                parts.append('Digital Sales Specialist')
            else:
                parts.append('Sales' + (' Specialist' if seniority == 'senior' else ' Representative' if not seniority else ''))
        elif function == 'engineering':
            if specialization == 'frontend':
                parts.append('Frontend Developer')
            elif specialization == 'backend':
                parts.append('Backend Developer')
            elif specialization == 'fullstack':
                parts.append('Full Stack Developer')
            elif specialization == 'mobile':
                parts.append('Mobile Developer')
            elif specialization == 'devops':
                parts.append('DevOps Engineer')
            elif 'platform' in cleaned.lower():
                parts.append('Platform Engineer')
            elif 'network' in cleaned.lower():
                parts.append('Network Engineer')
            else:
                parts.append('Software Engineer' if 'software' in cleaned.lower() or 'developer' in cleaned.lower() 
                           else 'Engineer')
        elif function == 'banking':
            if specialization == 'frontend':
                parts.append('Frontend Developer')
            elif specialization == 'backend':
                parts.append('Backend Developer')
            elif specialization == 'fullstack':
                parts.append('Full Stack Developer')
            elif specialization == 'mobile':
                parts.append('Mobile Developer')
            elif specialization == 'devops':
                parts.append('DevOps Engineer')
            else:
                parts.append('Software Engineer' if 'software' in cleaned.lower() or 'developer' in cleaned.lower() 
                           else 'Engineer')
        elif function == 'banking':
            if specialization == 'personal_banking':
                parts.append('Personal Banker')
            elif specialization == 'corporate_banking':
                parts.append('Corporate Banker')
            elif specialization == 'investment_banking':
                parts.append('Investment Banker')
            else:
                parts.append('Banker')
        elif function == 'finance':
            if specialization == 'risk':
                parts.append('Risk Analyst')
            elif specialization == 'wealth':
                parts.append('Wealth Manager')
            else:
                parts.append('Finance Specialist')
        elif function == 'customer_service':
            parts.append('Customer Service Representative')
        elif function == 'product':
            parts.append('Product Manager')
        elif function == 'design':
            if 'ux' in cleaned.lower() or 'ui' in cleaned.lower():
                parts.append('UX/UI Designer')
            else:
                parts.append('Designer')
        elif function == 'hospitality':
            if 'chef' in cleaned.lower():
                parts.append('Chef')
            elif 'f&b' in cleaned.lower() or 'restaurant' in cleaned.lower():
                parts.append('F&B Staff')
            else:
                parts.append('Hospitality Staff')
        elif function == 'aviation':
            if 'pilot' in cleaned.lower() or 'officer' in cleaned.lower():
                parts.append('Pilot')
            elif 'cabin crew' in cleaned.lower():
                parts.append('Cabin Crew')
            else:
                parts.append('Aviation Staff')
        else:
            # Fallback - try to preserve meaningful parts
            words = cleaned.split()
            meaningful_words = [w for w in words if len(w) > 2 and w.lower() not in ['the', 'and', 'for', 'with']]
            if meaningful_words:
                parts.append(' '.join(meaningful_words[:3]).title())
            else:
                parts.append('Other')
        
        # Join parts
        result = ' '.join(parts) if parts else cleaned.title()
        
        # Final cleanup
        result = re.sub(r'\s+', ' ', result).strip()
        
        return result if result else original_title
    
    def normalize_all_titles(self, job_data: List[Dict]) -> Dict[str, str]:
        """Normalize all job titles and return mapping"""
        unique_titles = list(set(job['Job Title'] for job in job_data))
        
        normalization_map = {}
        for title in unique_titles:
            normalized = self.normalize_single_title(title)
            normalization_map[title] = normalized
        
        return normalization_map
    
    def apply_normalization(self, job_data: List[Dict], normalization_map: Dict[str, str]) -> List[Dict]:
        """Apply normalization to job data"""
        normalized_jobs = []
        
        for job in job_data:
            normalized_job = job.copy()
            original_title = job['Job Title']
            normalized_title = normalization_map.get(original_title, original_title)
            
            normalized_job['Original Job Title'] = original_title
            normalized_job['Normalized Job Title'] = normalized_title
            
            normalized_jobs.append(normalized_job)
        
        return normalized_jobs
    
    def analyze_results(self, normalization_map: Dict[str, str]) -> Dict:
        """Analyze normalization results"""
        original_count = len(normalization_map)
        normalized_count = len(set(normalization_map.values()))
        reduction_percentage = ((original_count - normalized_count) / original_count) * 100
        
        # Count categories
        category_counts = Counter(normalization_map.values())
        
        analysis = {
            'original_count': original_count,
            'normalized_count': normalized_count,
            'reduction_percentage': reduction_percentage,
            'top_categories': category_counts.most_common(10),
            'category_distribution': dict(category_counts)
        }
        
        return analysis

def main():
    print("🚀 Smart Job Title Normalizer")
    print("=" * 50)
    
    # Load job data
    try:
        with open('data_with_desc.json', 'r', encoding='utf-8') as f:
            job_data = json.load(f)
        print(f"✅ Loaded {len(job_data)} job records")
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return
    
    # Initialize normalizer
    normalizer = SmartJobTitleNormalizer()
    
    # Normalize titles
    print("🔄 Normalizing job titles...")
    normalization_map = normalizer.normalize_all_titles(job_data)
    
    # Apply normalization
    normalized_jobs = normalizer.apply_normalization(job_data, normalization_map)
    
    # Save results
    with open('smart_normalized_jobs.json', 'w', encoding='utf-8') as f:
        json.dump(normalized_jobs, f, indent=2, ensure_ascii=False)
    
    with open('normalization_mapping.json', 'w', encoding='utf-8') as f:
        json.dump(normalization_map, f, indent=2, ensure_ascii=False)
    
    # Analyze results
    analysis = normalizer.analyze_results(normalization_map)
    
    print(f"\n📊 NORMALIZATION RESULTS:")
    print(f"   Original unique titles: {analysis['original_count']}")
    print(f"   Normalized categories: {analysis['normalized_count']}")
    print(f"   Reduction: {analysis['reduction_percentage']:.1f}%")
    
    print(f"\n🏆 TOP NORMALIZED CATEGORIES:")
    for category, count in analysis['top_categories']:
        print(f"   {category}: {count} positions")
    
    print(f"\n🔍 SAMPLE NORMALIZATIONS:")
    sample_items = list(normalization_map.items())[:15]
    for original, normalized in sample_items:
        print(f"   {original[:50]:<50} → {normalized}")
    
    print(f"\n✅ Files saved:")
    print(f"   - smart_normalized_jobs.json (normalized job data)")
    print(f"   - normalization_mapping.json (title mappings)")

if __name__ == "__main__":
    main()
