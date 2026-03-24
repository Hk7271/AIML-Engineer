def macro_tool(query: str):
    q = query.lower()

    if "inflation" in q:
        return """
Inflation

Definition:
Increase in general price levels over time.

Market Impact:
- High inflation reduces purchasing power
- Leads to interest rate hikes
- Negative for equity valuations in short term

Equity Market Insight:
Sectors like FMCG may face margin pressure, while banks may benefit from higher rates.

Risk Note:
Persistent inflation can slow economic growth.
"""

    elif "repo" in q or "interest rate" in q:
        return """
Interest Rates / Repo Rate

Definition:
Rate at which central bank lends to commercial banks.

Market Impact:
- Higher rates → costlier borrowing → pressure on equities
- Lower rates → liquidity boost → bullish for markets

Sector Impact:
- Banking and NBFCs directly affected
- Rate-sensitive sectors like real estate react strongly

Risk Note:
Rapid rate changes can increase market volatility.
"""

    elif "fii" in q or "dii" in q:
        return """
FII / DII Flows

Definition:
- FII: Foreign Institutional Investors
- DII: Domestic Institutional Investors

Market Impact:
- FII inflows support market rallies
- FII outflows can trigger corrections

Practical Insight:
Markets often track FII activity closely in the short term.

Risk Note:
Global factors heavily influence FII behavior.
"""

    elif "gdp" in q:
        return """
GDP (Gross Domestic Product)

Definition:
Total value of goods and services produced in an economy.

Market Impact:
- Strong GDP growth supports equity markets
- Weak growth signals slowdown

Practical Insight:
Sustained GDP growth attracts long-term investments.

Risk Note:
Growth without earnings expansion may not sustain markets.
"""

    return """
Macroeconomic Overview

Key Drivers:
- Inflation
- Interest rates
- Liquidity (FII/DII flows)
- Economic growth (GDP)

Market Insight:
Macroeconomic conditions influence long-term market direction.

Risk Note:
Global events and policy decisions can create volatility.
"""