"""
License Handler for InsurTech MCP
Handles license validation for Solo and Pro editions
"""

import os
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class LicenseHandler:
    """Handles license validation and feature gating"""
    
    def __init__(self):
        self.license_key = os.getenv("IABB_LICENSE_KEY", "")
        self.is_licensed = bool(self.license_key)
        self.edition = "pro" if self.is_licensed else "lite"
        
        if self.is_licensed:
            logger.info(f"License key found: {self.license_key[:10]}... (edition: {self.edition})")
        else:
            logger.info("No license key found, running in Lite edition")
    
    def check_feature(self, feature: str) -> bool:
        """Check if a feature is available in current edition"""
        
        lite_features = [
            "analyze_policy_basic",
            "assess_risk_basic",
            "compare_policies_basic",
        ]
        
        solo_features = lite_features + [
            "analyze_policy_advanced",
            "assess_risk_advanced",
            "compare_policies_detailed",
            "generate_claim_report_basic",
        ]
        
        pro_features = solo_features + [
            "analyze_policy_unlimited",
            "assess_risk_comprehensive",
            "compare_policies_unlimited",
            "generate_claim_report_advanced",
            "signal_loop",
            "multi_insurer_support",
        ]
        
        if self.edition == "pro":
            return feature in pro_features
        elif self.edition == "solo":
            return feature in solo_features
        else:  # lite
            return feature in lite_features
    
    def get_max_policies(self) -> int:
        """Get maximum policies that can be analyzed"""
        if self.edition == "pro":
            return float('inf')
        elif self.edition == "solo":
            return 10
        else:  # lite
            return 3
    
    def get_risk_assessment_level(self) -> str:
        """Get risk assessment level"""
        if self.edition == "pro":
            return "comprehensive"
        elif self.edition == "solo":
            return "advanced"
        else:  # lite
            return "basic"
    
    def has_signal_loop(self) -> bool:
        """Check if Signal Loop is enabled"""
        return self.edition == "pro"
    
    def has_claim_report(self) -> bool:
        """Check if claim report generation is enabled"""
        return self.edition in ["solo", "pro"]
    
    def has_multi_insurer(self) -> bool:
        """Check if multi-insurer support is enabled"""
        return self.edition == "pro"
