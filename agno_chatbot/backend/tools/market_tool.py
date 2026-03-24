from services.yahoo_finance import fetch_symbol
from services.symbol_resolver import resolve_symbol
from tools.formatter import format_market_response


SYMBOL_MAP = {
    "nifty": "^NSEI",
    "bank nifty": "^NSEBANK",
    "sensex": "^BSESN",
    "dow": "^DJI",
    "nasdaq": "^IXIC",
    "crude": "CL=F",
    "gold": "GC=F",
}


def market_tool(query: str):
    q = query.lower()

    for key, symbol in SYMBOL_MAP.items():
        if key in q:
            return format_market_response(fetch_symbol(symbol))

    symbol = resolve_symbol(query)

    if symbol:
        return format_market_response(fetch_symbol(symbol))

    return "❌ Could not identify the asset. Try using stock name or ticker."