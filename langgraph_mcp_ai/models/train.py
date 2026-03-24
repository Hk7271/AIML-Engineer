from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

texts = [
  
    "The benchmark index surged to a new all-time high amidst strong global cues.",
    "Investor wealth grew significantly as mid-cap stocks rallied across the board.",
    "The tech sector led the bull run today, posting double-digit gains.",
    "Stronger-than-expected quarterly earnings boosted confidence in the banking sector.",
    "The market closed firmly in the green for the fifth consecutive trading session.",
    "Blue-chip stocks witnessed heavy buying volume, indicating strong institutional support.",
    "Optimism surrounding the new trade deal sparked a massive buying spree.",
    "The company's stock skyrocketed after management announced a lucrative dividend payout.",
    "Retail investors rejoiced as their portfolio values hit record highs this month.",
    "The indices gapped up at the open and maintained their upward momentum throughout the day.",
    "Positive economic data triggered a broad-based market recovery.",
    "The auto sector outperformed expectations, driving the broader market index higher.",
    "Foreign institutional investors injected massive capital, lifting market sentiment.",
    "The successful IPO listing added immense value to shareholder portfolios.",
    "A dovish stance from the central bank fueled a spectacular market rally.",
    "The stock broke through its major resistance level, signaling a strong uptrend.",
    "Dividend-yielding stocks are seeing robust demand from retail buyers.",
    "Excellent quarterly guidance pushed the company's shares up by 8%.",
    "Wall Street celebrated as inflation cooled faster than anticipated.",
    "The energy index hit a 52-week high, backed by rising commodity demand.",
    "Confidence is returning to the markets as geopolitical tensions finally ease.",
    "The small-cap index broke out of its consolidation phase with massive bullish momentum.",
    "Strong retail sales data provided a much-needed tailwind for consumer stocks.",
    "Traders are exceptionally optimistic about the upcoming earnings season.",
    "The closing bell marked one of the most profitable trading days of the year.",
    
   
    "The stock market plummeted today following unexpected interest rate hikes.",
    "Panic selling wiped out billions in investor wealth in a matter of hours.",
    "The benchmark index crashed below its crucial psychological support level.",
    "Disappointing earnings reports triggered a massive sell-off in the IT sector.",
    "Global recession fears dragged the major indices deep into the red.",
    "The stock nosedived after the CEO announced his sudden resignation.",
    "Bearish sentiment gripped the market as inflation data came in hotter than expected.",
    "Trading was halted temporarily due to a severe market-wide flash crash.",
    "The company's shares hit a 52-week low amid ongoing regulatory investigations.",
    "Rising crude oil prices cast a dark shadow over aviation and logistics stocks.",
    "Heavy profit booking in late trade erased all the morning gains.",
    "The market ended in negative territory for the third straight week.",
    "Institutional investors dumped banking stocks amid rising non-performing asset concerns.",
    "The IPO had a disastrous debut, listing at a 15% discount to its issue price.",
    "A sudden geopolitical crisis triggered a flight to safety, crashing equities.",
    "Weak consumer demand forecasts led to a sharp downgrade of retail stocks.",
    "The index failed to sustain higher levels and succumbed to aggressive short selling.",
    "Downgrades from major brokerages caused the stock to tumble by over 10%.",
    "Investor morale is at an all-time low due to continuous market volatility.",
    "The real estate sector underperformed significantly due to rising mortgage rates.",
    "A massive liquidity crunch sent shockwaves through the mid-cap space.",
    "The stock broke its long-term trendline, signaling further downside potential.",
    "Widespread fear of a market bubble bursting is causing investors to hoard cash.",
    "The sudden tariff imposition led to a brutal bloodbath in manufacturing stocks.",
    "The closing bell cemented one of the worst weekly market performances in a decade."
]

labels = [
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
]

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, labels)

joblib.dump(model,"sentiment.pkl")
joblib.dump(vectorizer,"vectorizer.pkl")