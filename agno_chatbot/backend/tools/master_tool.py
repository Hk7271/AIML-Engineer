from tools.market_tool import market_tool
from tools.mf_tool import mf_tool
from tools.analysis_tool import analysis_tool
from tools.router import classify_query


def master_tool(query: str):
    category = classify_query(query)

    if category == "market":
        return market_tool(query)

    elif category == "analysis":
        # combine data + insight
        market_data = market_tool(query)
        analysis = analysis_tool(query)

        return f"{market_data}\n\n{analysis}"

    elif category == "mf":
        return mf_tool(query)

    elif category == "macro":
        return """
 Macro Economic Insight

Key Drivers:
- Interest rates (RBI / Fed)
- Inflation trends
- Liquidity (FII/DII flows)

 Impact:
Higher rates → pressure on equities  
Lower rates → bullish for markets  

 Watch:
Upcoming policy decisions & inflation data
"""

    elif category == "derivatives":
        return """
 Derivatives Overview

F&O includes futures and options trading.

Key Concepts:
- Call/Put options
- Open Interest (OI)
- Implied Volatility (IV)

 Insight:
High OI buildup indicates strong positioning.

 Risk:
Highly leveraged → suitable for experienced traders only
"""

    elif category == "fundamental":
        return """
 Fundamental Analysis

Key Metrics:
- P/E Ratio
- EPS
- ROE / ROCE
- Debt levels

 Insight:
Strong fundamentals → long-term wealth creation

Watch:
Overvaluation risk in high P/E stocks
"""

    return "Please clarify your financial query."