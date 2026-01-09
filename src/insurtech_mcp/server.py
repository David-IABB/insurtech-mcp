"""
FastMCP Server for InsurTech MCP
"""

import logging
import os
from dotenv import load_dotenv
from fastmcp import FastMCP
from .license_handler import LicenseHandler
from .lite_engine import LiteEngine

load_dotenv()

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Initialize license handler
license_handler = LicenseHandler()

# Initialize engine based on edition
if license_handler.edition == "lite":
    engine = LiteEngine()
else:
    # For Solo and Pro, we would import ProEngine
    # For now, use LiteEngine as fallback
    engine = LiteEngine()

mcp = FastMCP("insurtech")

# Import tools
from .tools import (
    analyze_policy_clauses,
    assess_insurance_risk,
    compare_insurance_policies,
    generate_claim_report,
)

mcp.add_tool(analyze_policy_clauses)
mcp.add_tool(assess_insurance_risk)
mcp.add_tool(compare_insurance_policies)
mcp.add_tool(generate_claim_report)

logger.info("InsurTech MCP server initialized with 4 tools")
logger.info(f"Edition: {license_handler.edition}")
logger.info(f"Langfuse enabled: {os.getenv('LANGFUSE_PUBLIC_KEY', 'NOT SET') != 'NOT SET'}")

def main():
    logger.info("Starting InsurTech MCP server...")
    mcp.run()

if __name__ == "__main__":
    main()
