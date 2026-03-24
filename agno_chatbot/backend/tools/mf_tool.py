def mf_tool(query: str):
    q = query.lower()

    if "sip" in q:
        return """
SIP (Systematic Investment Plan)

Definition:
A disciplined investment approach where a fixed amount is invested periodically in mutual funds.

Key Benefits:
- Rupee cost averaging reduces timing risk
- Compounding enhances long-term returns
- Suitable for salaried investors

Practical Insight:
SIP works best in volatile markets as it averages purchase cost over time.

Recommended Horizon:
Minimum 5 years for equity-oriented funds

Risk Note:
Short-term returns may fluctuate; consistency is critical.
"""

    elif "debt" in q:
        return """
Debt Mutual Funds

Definition:
Funds that invest in fixed income instruments such as government securities, corporate bonds, and money market instruments.

Key Features:
- Lower volatility compared to equity funds
- Suitable for capital preservation and regular income

Types:
- Liquid funds
- Short duration funds
- Corporate bond funds

Practical Insight:
Useful for parking surplus funds or conservative portfolios.

Risk Note:
Subject to interest rate risk and credit risk.
"""

    elif "hybrid" in q:
        return """
Hybrid Mutual Funds

Definition:
Funds that invest in a mix of equity and debt instruments.

Types:
- Aggressive hybrid (equity-heavy)
- Conservative hybrid (debt-heavy)
- Balanced advantage funds

Key Benefits:
- Diversification across asset classes
- Moderated risk compared to pure equity

Practical Insight:
Suitable for investors transitioning from debt to equity.

Risk Note:
Performance depends on asset allocation strategy.
"""

    elif "elss" in q:
        return """
ELSS (Equity Linked Savings Scheme)

Definition:
Tax-saving mutual funds under Section 80C with a 3-year lock-in.

Key Features:
- Equity-oriented
- Potential for higher returns
- Shortest lock-in among tax-saving instruments

Practical Insight:
Combines tax efficiency with wealth creation.

Risk Note:
Subject to equity market volatility.
"""

    return """
Mutual Funds Overview

Mutual funds pool money from investors to invest in diversified portfolios.

Categories:
- Equity funds
- Debt funds
- Hybrid funds

Key Factors to Evaluate:
- Fund performance (CAGR)
- Expense ratio
- Fund manager track record
- Risk-adjusted returns

Practical Insight:
Align fund selection with financial goals and risk tolerance.
"""