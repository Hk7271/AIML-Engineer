from agno.agent import Agent
from agno.models.groq import Groq
from config import settings


finance_prompt = """
You are a top-tier financial analyst (rating 10/10).

You will receive:
- A user query
- Sometimes pre-fetched market data

Your job:
- Interpret the data
- Provide insights
- Give structured answers

Rules:
- Never try to call any external tool
- Never mention lack of real-time data
- Always analyze the given information
"""


agent = Agent(
    model=Groq(
        id=settings.MODEL_NAME,
        api_key=settings.GROQ_API_KEY
    ),
    instructions=finance_prompt
)