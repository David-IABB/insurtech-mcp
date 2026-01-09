"""
Analyze Policy Clauses Tool for InsurTech MCP
"""

from fastmcp import FastMCP
from typing import Dict, Any

mcp = FastMCP("insurtech")

@mcp.tool()
def analyze_policy_clauses(
    policy_text: str,
    insurance_type: str = "auto",
    jurisdiction: str = "belgium"
) -> Dict[str, Any]:
    """
    Analyze insurance policy clauses and identify key terms
    
    Args:
        policy_text: Full text of the insurance policy
        insurance_type: Type of insurance (auto, home, health, etc.)
        jurisdiction: Legal jurisdiction (belgium, france, germany, etc.)
    
    Returns:
        Dictionary with clause analysis results
    """
    
    # Extract key clauses
    clauses = {
        "coverage": _extract_coverage_clause(policy_text),
        "exclusions": _extract_exclusions_clause(policy_text),
        "premium": _extract_premium_clause(policy_text),
        "deductible": _extract_deductible_clause(policy_text),
        "claims": _extract_claims_clause(policy_text),
    }
    
    # Count pages (rough estimate)
    pages = len(policy_text) // 3000
    
    return {
        "insurance_type": insurance_type,
        "jurisdiction": jurisdiction,
        "pages": pages,
        "clauses": clauses,
        "total_clauses": sum(1 for c in clauses.values() if c["found"]),
        "missing_clauses": [k for k, v in clauses.items() if not v["found"]],
    }

def _extract_coverage_clause(text: str) -> Dict[str, Any]:
    """Extract coverage clause"""
    import re
    patterns = [
        r"(?:coverage|couverture|garantie)",
        r"(?:insured|assur|personne assuree)",
        r"(?:benefits|avantages|prestations)",
    ]
    
    found = any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)
    
    return {
        "found": found,
        "text": "Coverage clause found" if found else "Coverage clause not found",
    }

def _extract_exclusions_clause(text: str) -> Dict[str, Any]:
    """Extract exclusions clause"""
    import re
    patterns = [
        r"(?:exclusion|non couvert|non garanti)",
        r"(?:not covered|exempt|exonere)",
    ]
    
    found = any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)
    
    return {
        "found": found,
        "text": "Exclusions clause found" if found else "Exclusions clause not found",
    }

def _extract_premium_clause(text: str) -> Dict[str, Any]:
    """Extract premium clause"""
    import re
    patterns = [
        r"(?:premium|prime|cotisation)",
        r"(?:payment|paiement|facturation)",
    ]
    
    found = any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)
    
    return {
        "found": found,
        "text": "Premium clause found" if found else "Premium clause not found",
    }

def _extract_deductible_clause(text: str) -> Dict[str, Any]:
    """Extract deductible clause"""
    import re
    patterns = [
        r"(?:deductible|franchise|exoneration)",
        r"(?:excess|participation|quote-part)",
    ]
    
    found = any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)
    
    return {
        "found": found,
        "text": "Deductible clause found" if found else "Deductible clause not found",
    }

def _extract_claims_clause(text: str) -> Dict[str, Any]:
    """Extract claims clause"""
    import re
    patterns = [
        r"(?:claim|sinistre|reclamation)",
        r"(?:indemnisation|compensation|paiement)",
    ]
    
    found = any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)
    
    return {
        "found": found,
        "text": "Claims clause found" if found else "Claims clause not found",
    }
