"""
Assess Insurance Risk Tool for InsurTech MCP
"""

from fastmcp import FastMCP
from typing import Dict, Any

mcp = FastMCP("insurtech")

@mcp.tool()
def assess_insurance_risk(
    risk_data: Dict[str, Any],
    insurance_type: str = "auto",
    jurisdiction: str = "belgium"
) -> Dict[str, Any]:
    """
    Assess insurance risks and provide premium estimates
    
    Args:
        risk_data: Dictionary with risk factors (age, value, location, etc.)
        insurance_type: Type of insurance (auto, home, health, etc.)
        jurisdiction: Legal jurisdiction (belgium, france, germany, etc.)
    
    Returns:
        Dictionary with risk assessment results
    """
    
    # Calculate risk factors
    age_risk = _assess_age_risk(risk_data.get("driver_age", 0))
    value_risk = _assess_value_risk(risk_data.get("vehicle_value", 0))
    location_risk = _assess_location_risk(risk_data.get("location", ""))
    experience_risk = _assess_experience_risk(risk_data.get("driving_experience_years", 0))
    
    # Calculate overall risk score
    risk_score = (
        age_risk["score"] * 0.2 +
        value_risk["score"] * 0.3 +
        location_risk["score"] * 0.3 +
        experience_risk["score"] * 0.2
    )
    
    # Normalize to 0-100
    risk_score = min(risk_score, 100)
    
    # Determine risk level
    risk_level = _determine_risk_level(risk_score)
    
    # Estimate premium (simplified calculation)
    base_premium = _get_base_premium(insurance_type)
    premium_multiplier = 1.0 + (risk_score / 100.0) * 2.0  # Risk doubles premium
    estimated_premium = base_premium * premium_multiplier
    
    return {
        "insurance_type": insurance_type,
        "jurisdiction": jurisdiction,
        "risk_factors": {
            "age": age_risk,
            "value": value_risk,
            "location": location_risk,
            "experience": experience_risk,
        },
        "overall_risk_score": risk_score,
        "risk_level": risk_level,
        "premium_estimate": estimated_premium,
        "premium_multiplier": premium_multiplier,
    }

def _assess_age_risk(age: int) -> Dict[str, Any]:
    """Assess age-related risk"""
    
    if age < 21:
        return {"score": 10, "level": "low", "description": "Young driver"}
    elif age < 25:
        return {"score": 20, "level": "low", "description": "Young adult"}
    elif age < 30:
        return {"score": 30, "level": "medium", "description": "Adult driver"}
    elif age < 50:
        return {"score": 40, "level": "medium", "description": "Mature driver"}
    elif age < 65:
        return {"score": 60, "level": "high", "description": "Senior driver"}
    else:
        return {"score": 80, "level": "high", "description": "Elderly driver"}

def _assess_value_risk(value: float) -> Dict[str, Any]:
    """Assess value-related risk"""
    
    if value < 5000:
        return {"score": 10, "level": "low", "description": "Low value vehicle"}
    elif value < 15000:
        return {"score": 20, "level": "low", "description": "Medium value vehicle"}
    elif value < 30000:
        return {"score": 30, "level": "medium", "description": "High value vehicle"}
    elif value < 50000:
        return {"score": 50, "level": "high", "description": "Very high value vehicle"}
    else:
        return {"score": 70, "level": "high", "description": "Luxury vehicle"}

def _assess_location_risk(location: str) -> Dict[str, Any]:
    """Assess location-related risk"""
    
    high_risk_locations = ["Bruxelles", "Anvers", "Lige", "Gand"]
    medium_risk_locations = ["Bruges", "Namur", "Mons", "Charleroi"]
    
    location_lower = location.lower()
    
    if any(city.lower() in location_lower for city in high_risk_locations):
        return {"score": 30, "level": "high", "description": "High risk urban area"}
    elif any(city.lower() in location_lower for city in medium_risk_locations):
        return {"score": 20, "level": "medium", "description": "Medium risk urban area"}
    else:
        return {"score": 10, "level": "low", "description": "Lower risk area"}

def _assess_experience_risk(years: int) -> Dict[str, Any]:
    """Assess experience-related risk"""
    
    if years >= 10:
        return {"score": 10, "level": "low", "description": "Experienced driver"}
    elif years >= 5:
        return {"score": 20, "level": "low", "description": "Moderately experienced"}
    elif years >= 2:
        return {"score": 40, "level": "medium", "description": "Some experience"}
    elif years >= 1:
        return {"score": 60, "level": "high", "description": "Limited experience"}
    else:
        return {"score": 80, "level": "high", "description": "No experience"}

def _determine_risk_level(score: float) -> str:
    """Determine risk level based on score"""
    
    if score >= 70:
        return "high"
    elif score >= 40:
        return "medium"
    else:
        return "low"

def _get_base_premium(insurance_type: str) -> float:
    """Get base premium for insurance type"""
    
    base_premiums = {
        "auto": 500.0,
        "home": 300.0,
        "health": 400.0,
        "life": 200.0,
    }
    
    return base_premiums.get(insurance_type, 300.0)
