from fastapi import FastAPI
import joblib
from shared.schemas import TextInput
from agent.agent import router as agent_router

model = joblib.load("models/sentiment.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

app = FastAPI()

@app.post("/sentiment")
def sentiment(data: TextInput):

    vec = vectorizer.transform([data.text])
    pred = model.predict(vec)[0]

    return {
        "label" : "Positive" if pred == 1 else "Negative"
    }

@app.post("/risk")
def risk(data: TextInput):
    keywords = [
    
    "surged", "rallied", "bull run", "boosted", "green", "strong", 
    "optimism", "skyrocketed", "record highs", "gapped up", "recovery", 
    "outperformed", "lifting", "successful", "rally", "uptrend", 
    "robust", "high", "confidence", "bullish", "tailwind", 
    "optimistic", "profitable", "breakout", "dividend",

    
    "plummeted", "panic", "wiped out", "crashed", "sell-off", "red", 
    "nosedived", "bearish", "halted", "flash crash", "low", "erased", 
    "negative", "dumped", "disastrous", "downgrade", "short selling", 
    "tumble", "underperformed", "shockwaves", "downside", "fear", 
    "bloodbath", "worst", "recession", "crunch"
]
    
    text = data.text.lower()

    risk_flag = any(
    keyword in text
    for keyword in keywords
    )

    return {
        "risk" : "High" if risk_flag else "Low"
    }

app.include_router(agent_router)