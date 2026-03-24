import logging,os
import time
from agno.tools import tool

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

@tool
def risk_detector(text:str) -> str:
    """
    Detect financial risk signals in market text
    """

    text = text.lower()

    keywords = ["crash","panic","collapse","sell-off","bearish","bloodbath","recession","fear"]

    if any(word in text for word in keywords):
        return "High Risk"
    
    
    
    return "Low Risk"

@tool
def market_sentiment(text: str) -> str:
    """
    Detect bullish or bearish sentiment in market news
    """

    text = text.lower()

    positive_words = ["bull","bullish","surge","rally","growth","optimism","profit","record highs"]

    negative_words = ["crash","panic","collapse","sell-off","bearish","bloodbath","recession","fear","decline"]

    if any(word in text for word in positive_words):
        return "Positive Sentiment"

    if any(word in text for word in negative_words):
        return "Negative Sentiment"

    return "Neutral Sentiment"