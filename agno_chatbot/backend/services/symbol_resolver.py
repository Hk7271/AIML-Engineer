import yfinance as yf

# Known mappings (expand gradually)
STOCK_DATABASE = {
    "reliance": "RELIANCE.NS",
    "tcs": "TCS.NS",
    "infosys": "INFY.NS",
    "hdfc bank": "HDFCBANK.NS",
    "icici bank": "ICICIBANK.NS",
    "sbi": "SBIN.NS",
    "adani green": "ADANIGREEN.NS",
    "adani ports": "ADANIPORTS.NS",
    "itc": "ITC.NS",
    "lt": "LT.NS"
}


def resolve_symbol(query: str):
    q = query.lower()

    # 1. Exact match
    for name, symbol in STOCK_DATABASE.items():
        if name in q:
            return symbol

    # 2. Try direct ticker (advanced users)
    cleaned = query.upper().replace(" ", "")
    if len(cleaned) <= 12:
        try:
            ticker = yf.Ticker(cleaned)
            data = ticker.history(period="1d")

            if not data.empty:
                return cleaned
        except:
            pass

    return None