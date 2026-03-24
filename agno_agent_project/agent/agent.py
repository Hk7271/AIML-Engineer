from agno.agent import Agent
from utils.llm import get_model
from tools.tools import risk_detector,market_sentiment

financial_agent = Agent(
    model = get_model(),
    tools=[
        risk_detector, market_sentiment
    ],
    instructions="""
You are a financial market analysis assistant.

You help analyze market news and detect:
- financial risk
- market sentiment

Use tools whenever necessary before giving a final answer.
"""
)
