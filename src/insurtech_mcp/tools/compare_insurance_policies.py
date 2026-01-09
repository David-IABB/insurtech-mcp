"""
Compare Insurance Policies Tool for InsurTech MCP
"""

from fastmcp import FastMCP
from typing import Dict, Any, List

mcp = FastMCP("insurtech")

@mcp.tool()
def compare_insurance_policies(
    policy_a_text: str,
    policy_b_text: str,
    insurance_type: str = "auto",
    focus_areas: List[str] = None
) -> Dict[str, Any]:
    """
    Compare multiple insurance policies and identify best value
    
    Args:
        policy_a_text: Full text of policy A
        policy_b_text: Full text of policy B
        insurance_type: Type of insurance (auto, home, health, etc.)
        focus_areas: List of areas to focus on (price, coverage, exclusions, etc.)
    
    Returns:
        Dictionary with comparison results
    """
    
    # Analyze both policies
    analysis_a = _analyze_policy(policy_a_text, insurance_type)
    analysis_b = _analyze_policy(policy_b_text, insurance_type)
    
    # Compare based on focus areas
    if focus_areas is None:
        focus_areas = ["price", "coverage", "exclusions", "deductible"]
    
    comparison = {}
    
    for area in focus_areas:
        if area == "price":
            comparison["price"] = _compare_price(analysis_a, analysis_b)
        elif area == "coverage":
            comparison["coverage"] = _compare_coverage(analysis_a, analysis_b)
        elif area == "exclusions":
            comparison["exclusions"] = _compare_exclusions(analysis_a, analysis_b)
        elif area == "deductible":
            comparison["deductible"] = _compare_deductible(analysis_a, analysis_b)
    
    # Determine overall better value
    better_value = _determine_better_value(comparison)
    
    return {
        "policy_a": analysis_a,
        "policy_b": analysis_b,
        "comparison": comparison,
        "better_value": better_value,
        "focus_areas": focus_areas,
    }

def _analyze_policy(text: str, insurance_type: str) -> Dict[str, Any]:
    """Analyze a single policy"""
    
    # Extract key information
    clauses = {
        "coverage": _extract_coverage(text),
        "exclusions": _extract_exclusions(text),
        "premium": _extract_premium(text),
        "deductible": _extract_deductible(text),
    }
    
    # Count pages (rough estimate)
    pages = len(text) // 3000
    
    return {
        "pages": pages,
        "clauses": clauses,
    }

def _extract_coverage(text: str) -> Dict[str, Any]:
    """Extract coverage information"""
    import re
    
    coverage_keywords = [
        "coverage", "couverture", "garantie", "insured", "assure",
        "benefits", "avantages", "prestations"
    ]
    
    found = any(re.search(keyword, text, re.IGNORECASE) for keyword in coverage_keywords)
    
    # Estimate coverage extent
    coverage_extent = "full" if found else "limited"
    
    return {
        "found": found,
        "extent": coverage_extent,
    }

def _extract_exclusions(text: str) -> Dict[str, Any]:
    """Extract exclusion information"""
    import re
    
    exclusion_keywords = [
        "exclusion", "non couvert", "non garanti", "exempt",
        "not covered", "exonere"
    ]
    
    found = any(re.search(keyword, text, re.IGNORECASE) for keyword in exclusion_keywords)
    
    # Count exclusions
    exclusion_count = len(re.findall(r"(?:exclusion|non couvert|non garanti)", text, re.IGNORECASE))
    
    return {
        "found": found,
        "count": exclusion_count,
    }

def _extract_premium(text: str) -> Dict[str, Any]:
    """Extract premium information"""
    import re
    
    premium_patterns = [
        r"(?:premium|prime|cotisation)\s*[:\s]*\s*(\d+[.,]\d*)\s*EUR",
        r"(?:annual|annuel)\s*[:\s]*\s*(\d+[.,]\d*)\s*EUR",
    ]
    
    for pattern in premium_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            # Extract numeric value
            import re
            amount_match = re.search(r"(\d+[.,]\d+)", match.group())
            if amount_match:
                return {
                    "found": True,
                    "amount": float(amount_match.group()),
                    "currency": "EUR",
                }
    
    return {"found": False, "amount": 0.0, "currency": "EUR"}

def _extract_deductible(text: str) -> Dict[str, Any]:
    """Extract deductible information"""
    import re
    
    deductible_patterns = [
        r"(?:deductible|franchise|exoneration)\s*[:\s]*\s*(\d+[.,]\d*)\s*EUR",
    ]
    
    for pattern in deductible_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            # Extract numeric value
            import re
            amount_match = re.search(r"(\d+[.,]\d+)", match.group())
            if amount_match:
                return {
                    "found": True,
                    "amount": float(amount_match.group()),
                    "currency": "EUR",
                }
    
    return {"found": False, "amount": 0.0, "currency": "EUR"}

def _compare_price(analysis_a: Dict, analysis_b: Dict) -> Dict[str, Any]:
    """Compare price between policies"""
    
    price_a = analysis_a["clauses"]["premium"]["amount"]
    price_b = analysis_b["clauses"]["premium"]["amount"]
    
    price_diff = price_b - price_a
    better_policy = "policy_b" if price_diff < 0 else "policy_a" if price_diff > 0 else "equal"
    
    return {
        "policy_a_price": price_a,
        "policy_b_price": price_b,
        "price_difference": abs(price_diff),
        "better_value": better_policy,
    }

def _compare_coverage(analysis_a: Dict, analysis_b: Dict) -> Dict[str, Any]:
    """Compare coverage between policies"""
    
    coverage_a = analysis_a["clauses"]["coverage"]["extent"]
    coverage_b = analysis_b["clauses"]["coverage"]["extent"]
    
    # Compare coverage extent
    if coverage_a == "full" and coverage_b != "full":
        better_policy = "policy_a"
        comparison = "Policy A has better coverage"
    elif coverage_b == "full" and coverage_a != "full":
        better_policy = "policy_b"
        comparison = "Policy B has better coverage"
    else:
        better_policy = "equal"
        comparison = "Coverage is similar"
    
    return {
        "policy_a_coverage": coverage_a,
        "policy_b_coverage": coverage_b,
        "better_value": better_policy,
        "comparison": comparison,
    }

def _compare_exclusions(analysis_a: Dict, analysis_b: Dict) -> Dict[str, Any]:
    """Compare exclusions between policies"""
    
    exclusions_a = analysis_a["clauses"]["exclusions"]["count"]
    exclusions_b = analysis_b["clauses"]["exclusions"]["count"]
    
    exclusions_diff = exclusions_b - exclusions_a
    better_policy = "policy_a" if exclusions_diff < 0 else "policy_b" if exclusions_diff > 0 else "equal"
    
    return {
        "policy_a_exclusions": exclusions_a,
        "policy_b_exclusions": exclusions_b,
        "exclusions_difference": abs(exclusions_diff),
        "better_value": better_policy,
        "comparison": f"Policy {better_policy} has {abs(exclusions_diff)} fewer exclusions",
    }

def _compare_deductible(analysis_a: Dict, analysis_b: Dict) -> Dict[str, Any]:
    """Compare deductible between policies"""
    
    deductible_a = analysis_a["clauses"]["deductible"]["amount"]
    deductible_b = analysis_b["clauses"]["deductible"]["amount"]
    
    deductible_diff = deductible_b - deductible_a
    better_policy = "policy_a" if deductible_diff < 0 else "policy_b" if deductible_diff > 0 else "equal"
    
    return {
        "policy_a_deductible": deductible_a,
        "policy_b_deductible": deductible_b,
        "deductible_difference": abs(deductible_diff),
        "better_value": better_policy,
        "comparison": f"Policy {better_policy} has {abs(deductible_diff)} EUR lower deductible",
    }

def _determine_better_value(comparison: Dict[str, Any]) -> str:
    """Determine overall better value"""
    
    scores = {}
    
    # Score each comparison area
    if "price" in comparison:
        price_comparison = comparison["price"]
        scores["price"] = 1 if price_comparison["better_value"] != "equal" else 0
    
    if "coverage" in comparison:
        coverage_comparison = comparison["coverage"]
        scores["coverage"] = 1 if coverage_comparison["better_value"] != "equal" else 0
    
    if "exclusions" in comparison:
        exclusions_comparison = comparison["exclusions"]
        scores["exclusions"] = 1 if exclusions_comparison["better_value"] != "equal" else 0
    
    if "deductible" in comparison:
        deductible_comparison = comparison["deductible"]
        scores["deductible"] = 1 if deductible_comparison["better_value"] != "equal" else 0
    
    # Calculate overall score
    total_score = sum(scores.values())
    max_score = len(scores)
    
    if total_score > max_score / 2:
        return "policy_a"
    elif total_score < max_score / 2:
        return "policy_b"
    else:
        return "equal"
