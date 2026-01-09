"""
Generate Claim Report Tool for InsurTech MCP
"""

from fastmcp import FastMCP
from typing import Dict, Any

mcp = FastMCP("insurtech")

@mcp.tool()
def generate_claim_report(
    claim_data: Dict[str, Any],
    policy_text: str,
    insurance_type: str = "auto"
) -> Dict[str, Any]:
    """
    Generate comprehensive insurance claim report
    
    Args:
        claim_data: Dictionary with claim information
        policy_text: Full text of the insurance policy
        insurance_type: Type of insurance (auto, home, health, etc.)
    
    Returns:
        Dictionary with claim report results
    """
    
    # Extract claim information
    claim_id = claim_data.get("claim_id", "N/A")
    incident_date = claim_data.get("incident_date", "N/A")
    claim_type = claim_data.get("claim_type", "unknown")
    description = claim_data.get("description", "")
    estimated_loss = claim_data.get("estimated_loss", 0.0)
    
    # Analyze policy coverage
    policy_analysis = _analyze_policy_coverage(policy_text, claim_type)
    
    # Check if claim is covered
    coverage_status = _check_claim_coverage(policy_analysis, claim_type, description)
    
    # Calculate payable amount
    payable_amount = _calculate_payable_amount(coverage_status, estimated_loss, policy_analysis)
    
    # Determine recommended action
    recommended_action = _determine_action(coverage_status, payable_amount)
    
    return {
        "claim_id": claim_id,
        "incident_date": incident_date,
        "claim_type": claim_type,
        "description": description,
        "estimated_loss": estimated_loss,
        "coverage_status": coverage_status,
        "payable_amount": payable_amount,
        "recommended_action": recommended_action,
        "policy_analysis": policy_analysis,
        "currency": "EUR",
    }

def _analyze_policy_coverage(policy_text: str, claim_type: str) -> Dict[str, Any]:
    """Analyze policy coverage for the claim type"""
    
    import re
    
    # Check for claim type keywords
    if claim_type == "collision":
        keywords = ["collision", "accident", "dommages materiels"]
    elif claim_type == "theft":
        keywords = ["vol", "theft", "vol"]
    elif claim_type == "fire":
        keywords = ["incendie", "fire", "feu"]
    elif claim_type == "natural_disaster":
        keywords = ["catastrophe", "desastre naturelle", "inondation"]
    else:
        keywords = ["sinistre", "claim", "reclamation"]
    
    # Count keyword matches
    keyword_matches = sum(1 for keyword in keywords if re.search(keyword, policy_text, re.IGNORECASE))
    
    # Check for coverage clause
    has_coverage_clause = bool(re.search(r"(?:coverage|couverture|garantie)", policy_text, re.IGNORECASE))
    
    return {
        "has_coverage_clause": has_coverage_clause,
        "keyword_matches": keyword_matches,
        "coverage_score": min(keyword_matches * 10, 100),
    }

def _check_claim_coverage(policy_analysis: Dict, claim_type: str, description: str) -> str:
    """Check if the claim is covered by the policy"""
    
    coverage_score = policy_analysis["coverage_score"]
    
    # Basic coverage check
    if coverage_score >= 50:
        return "covered"
    elif coverage_score >= 20:
        return "partially_covered"
    else:
        return "not_covered"

def _calculate_payable_amount(coverage_status: str, estimated_loss: float, policy_analysis: Dict) -> float:
    """Calculate the payable amount based on coverage"""
    
    if coverage_status == "covered":
        return estimated_loss
    elif coverage_status == "partially_covered":
        # Apply 50% coverage
        return estimated_loss * 0.5
    else:  # not_covered
        return 0.0

def _determine_action(coverage_status: str, payable_amount: float) -> str:
    """Determine the recommended action for the claim"""
    
    if coverage_status == "covered":
        return "APPROUVÉ - Sinistre couvert"
    elif coverage_status == "partially_covered":
        return "PARTIELLEMENT APPROUVÉ - Couverture partielle"
    elif payable_amount > 0:
        return "EN ATTENTE - Vérification supplémentaire requise"
    else:
        return "REJETÉ - Sinistre non couvert"
