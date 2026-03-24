from tools.market_tool import market_tool


def analysis_tool(query: str):
    """
    Provides analytical interpretation of market data.
    Uses market_tool for fetching live data when needed.
    """

    # Step 1: Fetch market data (string output from formatter)
    market_output = market_tool(query)

    # Step 2: Basic interpretation logic (LLM will enhance further)
    analysis_text = """
Market Interpretation:

The current market behavior reflects short-term price movement within the day's range.

If price is near the higher range:
- Indicates buying interest
- Possible bullish momentum

If price is near the lower range:
- Indicates selling pressure
- Possible weakness in trend

For confirmation:
- Sustained movement above resistance is required for bullish continuation
- Breakdown below support may indicate further downside

Strategic View:
- Avoid aggressive entries at extremes
- Prefer staggered or disciplined investment approach

Risk Considerations:
- Market sentiment can shift due to global cues, macroeconomic data, or institutional flows
"""

    
    return f"""
Market Data:
{market_output}

{analysis_text}
"""