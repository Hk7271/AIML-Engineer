def format_market_response(data: dict):
    if "error" in data:
        return " Unable to fetch market data."

    price = data["price"]
    high = data["high"]
    low = data["low"]

    trend = "Neutral"
    if price > (high * 0.98):
        trend = "Bullish"
    elif price < (low * 1.02):
        trend = "Bearish"

    return f"""
 Asset: {data['symbol']}

 Price: {price}
 Day High: {high}
 Day Low: {low}

 Insight:
Current trend appears **{trend}** based on intraday positioning.

 Note:
Watch breakout above {high} or support near {low}.
"""