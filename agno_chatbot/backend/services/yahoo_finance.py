import yfinance as yf
import time

CACHE = {}
CACHE_TTL = 60  # seconds


def get_cached(symbol):
    if symbol in CACHE:
        data, ts = CACHE[symbol]
        if time.time() - ts < CACHE_TTL:
            return data
    return None


def set_cache(symbol, data):
    CACHE[symbol] = (data, time.time())


def fetch_symbol(symbol: str):
    cached = get_cached(symbol)
    if cached:
        return cached

    try:
        ticker = yf.Ticker(symbol)

        # 🔥 stable data (NO intraday)
        df = ticker.history(period="5d", interval="1d")

        if df.empty:
            raise Exception("No data returned")

        latest = df.iloc[-1]

        result = {
            "symbol": symbol,
            "price": round(latest["Close"], 2),
            "high": round(latest["High"], 2),
            "low": round(latest["Low"], 2),
        }

        set_cache(symbol, result)
        return result

    except Exception:
        return {
            "error": True,
            "symbol": symbol
        }