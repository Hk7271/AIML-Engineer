from fastapi import APIRouter
from pydantic import BaseModel
from langgraph.graph import StateGraph, MessagesState
from langgraph.prebuilt.tool_node import ToolNode
from langchain_core.tools import tool
from langchain_core.messages import AIMessage
from utils.mcp_client import run_mcp
from shared.schemas import TextInput
import json

router = APIRouter()

class UserInput(BaseModel):
    text: str

@tool 
def sentiment(text:str):
    """Analyze financial sentiment from text"""
    result = run_mcp("sentiment",text)
    return run_mcp("sentiment", text)

@tool
def risk(text: str):
    """Detect financial risk in text"""
    result = run_mcp("risk",text)
    return run_mcp("risk",text)

tool_node = ToolNode([sentiment, risk])

graph = StateGraph(MessagesState)
graph.add_node ("tools",tool_node)
graph.set_entry_point("tools")

app_graph = graph.compile()

def decide_tools(text: str):

    text = text.lower()

    positive_keywords = [
        "surged", "rallied", "bull run", "boosted", "green",
        "strong", "optimism", "skyrocketed", "record highs",
        "recovery", "outperformed", "lifting", "successful",
        "rally", "uptrend", "robust", "confidence",
        "bullish", "tailwind", "optimistic",
        "profitable", "breakout", "dividend"
    ]

    negative_keywords = [
        "plummeted", "panic", "wiped out", "crashed",
        "sell-off", "red", "nosedived", "bearish",
        "halted", "flash crash", "low", "erased",
        "negative", "dumped", "disastrous", "downgrade",
        "short selling", "tumble", "underperformed",
        "shockwaves", "downside", "fear",
        "bloodbath", "worst", "recession", "crunch"
    ]

    risk_words = negative_keywords

    positive_present = any(k in text for k in positive_keywords)
    negative_present = any(k in text for k in negative_keywords)

    call_risk = negative_present
    call_sentiment = positive_present or negative_present

    if call_risk and call_sentiment:
        return ["sentiment", "risk"]
    elif call_risk:
        return ["risk"]
    elif call_sentiment:
        return ["sentiment"]
    else:
        return ["sentiment"]

@router.post("/analyze")
def analyze(data: TextInput):

    tools_to_call = decide_tools(data.text)

    tool_calls = []

    for i, tool in enumerate(tools_to_call):
        tool_calls.append({
            "name": tool,
            "args": {"text": data.text},
            "id": str(i+1)
        })

    result = app_graph.invoke({
        "messages": [
            AIMessage(
                content="",
                tool_calls=tool_calls
            )
        ]
    })

    outputs = {}

    for msg in result["messages"]:
        if hasattr(msg, "content"):
            try:
                import json
                parsed = json.loads(msg.content) if isinstance(msg.content, str) else msg.content
                outputs.update(parsed)
            except:
                pass

    return outputs


    
