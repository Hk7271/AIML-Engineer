from mcp.server.fastmcp import FastMCP

mcp = FastMCP("financial-mcp-server")

@mcp.tool()
def market_sentiment(text: str) ->str:
    """
    Analyze market sentiment from financial text.
    Returns Positive Sentiment, Negative Sentiment, Mixed Sentiment or Neutral.
    """

    text = text.lower()

    positive_words = [
        "surge", "rally", "bull", "bullish", "growth", "recovery", "strong",
        "uptrend", "profit", "profits", "record", "optimistic", "green",
        "gains", "gain", "boost", "expansion", "momentum", "outperform",
        "breakout", "improvement", "positive", "strength", "high"
    ]

    negative_words = [
        "crash", "panic", "bear", "bearish", "loss", "losses", "decline",
        "drop", "fall", "plunge", "recession", "bankruptcy", "selloff",
        "fear", "collapse", "red", "downturn", "slowdown", "negative",
        "pressure", "risk", "downside", "weak", "wipeout"
    ]

    pos_flag = any(word in text for word in positive_words)
    neg_flag = any(word in text for word in negative_words)

    if pos_flag and neg_flag:
        return "Mixed Sentiment"

    if pos_flag:
        return "Positive Sentiment"

    if neg_flag:
        return "Negative Sentiment"

    return "Neutral Sentiment"

@mcp.tool()
def risk_detector(text:str) -> str:
    """
    Detect potential financial risk signals in text.
    Returns High Risk, Moderate Risk or Low Risk
    """

    text = text.lower()

    high_risk_words = [
        "crash", "collapse", "bankruptcy", "default", "recession",
        "panic", "liquidation", "credit crisis", "market crash",
        "financial crisis", "debt crisis", "meltdown"
    ]

    moderate_risk_words = [
        "volatility", "uncertainty", "slowdown", "decline",
        "bearish", "risk", "downturn", "instability",
        "pressure", "inflation", "rate hike"
    ]

    if any(word in text for word in high_risk_words):
        return "High Risk"

    if any(word in text for word in moderate_risk_words):
        return "Moderate Risk"

    return "Low Risk"   

if __name__ == "__main__":
    mcp.run()