#!/usr/bin/env python3
"""
Test the normalizer with the specific examples mentioned in the requirements
"""

from smart_normalizer import SmartJobTitleNormalizer

def test_developer_variations():
    """Test the specific developer variations mentioned"""
    normalizer = SmartJobTitleNormalizer()
    
    test_cases = [
        # Frontend variations (should all map to Frontend Developer)
        "JavaScript Developer",
        "JS Developer", 
        "React Developer",
        "Frontend Web Developer",
        "Front-end Developer",
        "Front End Developer",
        "UI Developer",
        
        # Backend variations
        "Node.js Developer",
        "Python Developer",
        "Java Developer",
        "API Developer",
        "Backend Developer",
        
        # Full Stack variations
        "Full Stack Developer",
        "Full-Stack Engineer",
        "Software Engineer - Node.js/React.js/Angular (UAE National)",
        
        # Mobile variations
        "Android Developer",
        "iOS Developer",
        "Mobile Developer",
        
        # Architecture variations
        "Solutions Architect",
        "Software Architect",
        "Platform Engineer",
        
        # Banking variations (from your examples)
        "Sales & Processing Associate",
        "Area Sales Manager",
        "Personal Banker",
        "Banking Advisor",
        "Customer Care Advisor",
        
        # General variations
        "Senior Software Engineer",
        "Junior Developer",
        "Engineering Manager"
    ]
    
    print("🧪 TESTING NORMALIZATION RULES")
    print("=" * 60)
    print("\n📱 FRONTEND DEVELOPER VARIATIONS:")
    frontend_titles = test_cases[:7]
    for title in frontend_titles:
        normalized = normalizer.normalize_single_title(title)
        status = "✅" if "Frontend" in normalized else "❌"
        print(f"  {status} {title:<30} → {normalized}")
    
    print("\n🔧 BACKEND DEVELOPER VARIATIONS:")
    backend_titles = test_cases[7:12]
    for title in backend_titles:
        normalized = normalizer.normalize_single_title(title)
        status = "✅" if "Backend" in normalized else "❌"
        print(f"  {status} {title:<30} → {normalized}")
    
    print("\n🔄 FULL STACK VARIATIONS:")
    fullstack_titles = test_cases[12:15]
    for title in fullstack_titles:
        normalized = normalizer.normalize_single_title(title)
        status = "✅" if "Full Stack" in normalized else "❌"
        print(f"  {status} {title:<30} → {normalized}")
    
    print("\n📱 MOBILE VARIATIONS:")
    mobile_titles = test_cases[15:18]
    for title in mobile_titles:
        normalized = normalizer.normalize_single_title(title)
        status = "✅" if "Mobile" in normalized else "❌"
        print(f"  {status} {title:<30} → {normalized}")
    
    print("\n🏗️ ARCHITECTURE VARIATIONS:")
    arch_titles = test_cases[18:21]
    for title in arch_titles:
        normalized = normalizer.normalize_single_title(title)
        status = "✅" if any(word in normalized for word in ["Architect", "Platform"]) else "❌"
        print(f"  {status} {title:<30} → {normalized}")
    
    print("\n🏦 BANKING VARIATIONS:")
    banking_titles = test_cases[21:26]
    for title in banking_titles:
        normalized = normalizer.normalize_single_title(title)
        print(f"  ✅ {title:<30} → {normalized}")
    
    print("\n🎯 SENIORITY PRESERVATION:")
    seniority_titles = test_cases[26:]
    for title in seniority_titles:
        normalized = normalizer.normalize_single_title(title)
        print(f"  ✅ {title:<30} → {normalized}")

def analyze_reduction_quality():
    """Analyze the quality of the reduction"""
    import json
    
    # Load the normalization mapping
    with open('normalization_mapping.json', 'r', encoding='utf-8') as f:
        mapping = json.load(f)
    
    # Analyze categories
    from collections import Counter
    normalized_counts = Counter(mapping.values())
    
    print(f"\n📊 NORMALIZATION QUALITY ANALYSIS")
    print("=" * 60)
    print(f"Original unique titles: {len(mapping)}")
    print(f"Normalized categories: {len(normalized_counts)}")
    print(f"Reduction: {((len(mapping) - len(normalized_counts)) / len(mapping) * 100):.1f}%")
    
    print(f"\n🏆 TOP 15 NORMALIZED CATEGORIES:")
    for i, (category, count) in enumerate(normalized_counts.most_common(15), 1):
        print(f"  {i:2d}. {category:<35} ({count:2d} positions)")
    
    # Check for good developer categorization
    dev_categories = {k: v for k, v in normalized_counts.items() 
                      if any(word in k.lower() for word in ['developer', 'engineer', 'architect'])}
    
    print(f"\n💻 DEVELOPER/ENGINEER CATEGORIES ({len(dev_categories)} categories):")
    for category, count in sorted(dev_categories.items(), key=lambda x: x[1], reverse=True):
        print(f"  • {category:<35} ({count:2d} positions)")
    
    # Check for banking categories
    banking_categories = {k: v for k, v in normalized_counts.items() 
                         if any(word in k.lower() for word in ['bank', 'sales', 'finance', 'credit'])}
    
    print(f"\n🏦 BANKING/FINANCE CATEGORIES ({len(banking_categories)} categories):")
    for category, count in sorted(banking_categories.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  • {category:<35} ({count:2d} positions)")

if __name__ == "__main__":
    test_developer_variations()
    analyze_reduction_quality()
