"""
Lite Engine for InsurTech MCP
Basic insurance policy analysis and risk assessment (Lite edition)
"""

import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class LiteEngine:
    """Lite edition engine with basic policy analysis"""
    
    def __init__(self):
        self.max_policies = 3
        self.risk_level = "basic"
        
        logger.info("InsurTech Lite Engine initialized")
        logger.info(f"Max policies: {self.max_policies}, Risk level: {self.risk_level}")
    
    def analyze_policy(self, policy_text: str) -> Dict[str, Any]:
        """Basic policy analysis (Lite edition)"""
        
        # Extract basic policy information
        clauses = self._extract_basic_clauses(policy_text)
        
        # Basic risk assessment
        risk_score = self._assess_risk_basic(policy_text)
        
        return {
            "clauses_count": len(clauses),
            "clauses": clauses,
            "risk_score": risk_score,
            "risk_level": self.risk_level,
            "edition": "lite"
        }
    
    def _extract_basic_clauses(self, policy_text: str) -> List[Dict[str, str]]:
        """Extract basic policy clauses"""
        
        basic_patterns = {
            "Coverage": r"(?:coverage|couverture|garantie)",
            "Exclusions": r"(?:exclusion|non couvert|non garanti)",
            "Premium": r"(?:prime|cotisation|paiement)",
            "Deductible": r"(?:franchise|deductible|exoneration)",
            "Claims": r"(?:sinistre|reclamation|claim)",
        }
        
        clauses = []
        
        for clause_type, pattern in basic_patterns.items():
            import re
            matches = re.findall(pattern, policy_text, re.IGNORECASE)
            if matches:
                clauses.append({
                    "type": clause_type,
                    "found": True,
                    "count": len(matches)
                })
        
        return clauses
    
    def _assess_risk_basic(self, policy_text: str) -> Dict[str, Any]:
        """Basic risk assessment (Lite edition)"""
        
        import re
        
        # Check for high-risk keywords
        high_risk_keywords = [
            "exclusion majeure",
            "non couvert",
            "franchise elevee",
            "limitation importante"
        ]
        
        risk_score = 0
        found_keywords = []
        
        for keyword in high_risk_keywords:
            if re.search(keyword, policy_text, re.IGNORECASE):
                risk_score += 10
                found_keywords.append(keyword)
        
        # Normalize risk score to 0-100
        risk_score = min(risk_score, 100)
        
        return {
            "score": risk_score,
            "level": "low" if risk_score < 30 else "medium" if risk_score < 60 else "high",
            "keywords_found": found_keywords,
            "assessment": "basic"
        }
    
    def compare_policies(self, policy1: str, policy2: str) -> Dict[str, Any]:
        """Basic policy comparison (Lite edition)"""
        
        analysis1 = self.analyze_policy(policy1)
        analysis2 = self.analyze_policy(policy2)
        
        return {
            "policy1": analysis1,
            "policy2": analysis2,
            "comparison": {
                "clauses_diff": analysis2["clauses_count"] - analysis1["clauses_count"],
                "risk_diff": analysis2["risk_score"]["score"] - analysis1["risk_score"]["score"],
            },
            "edition": "lite"
        }
    
    def generate_claim_report(self, claim_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate basic claim report (Lite edition)"""
        
        return {
            "claim_id": claim_data.get("claim_id", "N/A"),
            "policy_number": claim_data.get("policy_number", "N/A"),
            "incident_date": claim_data.get("incident_date", "N/A"),
            "description": claim_data.get("description", ""),
            "status": "submitted",
            "edition": "lite",
            "note": "Upgrade to Solo or Pro for advanced claim reporting"
        }
