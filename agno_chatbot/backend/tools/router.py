import re

def classify_query(query: str):
    q = query.lower()

    # Organized categories
    taxonomy = {
        "macro": [
            "inflation", "repo rate", "interest rate", "fed", "rbi", "gdp", "economy",
            "fii", "dii", "liquidity", "cpi", "fiscal", "deficit", "monetary", 
            "yield curve", "central bank", "basis points", "recession", "budget", 
            "quantitative easing", "tapering"
        ],
        "analysis": [
            "why market", "trend", "outlook", "forecast", "bullish", "bearish", 
            "correction", "crash", "rally", "support", "resistance", "volatility", 
            "sentiment", "analysis", "prediction", "rsi", "moving average", 
            "breakout", "macd", "oversold", "overbought", "candlestick", "vix"
        ],
        "mf": [
            "sip", "mutual fund", "mf", "nav", "expense ratio", "debt fund", 
            "equity fund", "hybrid fund", "elss", "index fund", "returns", 
            "lumpsum", "systematic investment", "portfolio allocation", "aum", 
            "exit load", "cagr", "small cap", "mid cap", "large cap", "folio", "amc"
        ],
        "derivatives": [
            "f&o", "futures", "options", "call", "put", "strike", "expiry", 
            "premium", "margin", "lot size", "open interest", "pcr", "iv", "greeks",
            "short covering", "long buildup", "straddle"
        ],
        "market": [
            "price", "today", "now", "live", "close", "closing", "trading", 
            "current", "value", "quote", "index", "stock", "share", "market level", 
            "opening", "high", "low", "dividend", "ipo", "ticker", "nse", "bse", 
            "market cap", "volume", "listing", "shareholding", "bonus issue", "split"
        ],
        "fundamental": [
            "eps", "pe ratio", "p/e", "roe", "roce", "ebitda", "debt", "results", 
            "quarterly", "buyback", "merger", "balance sheet", "audit", "sebi"
        ]
    }

    scores = {key: 0 for key in taxonomy}

    for category, keywords in taxonomy.items():
        for word in keywords:
            pattern = rf"\b{re.escape(word)}\b"
            if re.search(pattern, q):
                scores[category] += 1

    # pick best category
    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "general"

    return best_category