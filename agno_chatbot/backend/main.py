from fastapi import FastAPI
from pydantic import BaseModel

from agent import agent
from tools.master_tool import master_tool
from tools.router import classify_query

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(req: ChatRequest):
    query = req.message

    category = classify_query(query)

    #  FORCE TOOL EXECUTION (NO LLM DECISION)
    if category in ["market", "analysis"]:
        tool_output = master_tool(query)

        # now pass result to LLM for polishing
        response = agent.run(
            f"User query: {query}\n\nTool data:\n{tool_output}\n\nExplain this like a financial analyst."
        )

        return {"response": response.content}

    elif category in ["mf", "macro", "derivatives", "fundamental"]:
        tool_output = master_tool(query)
        return {"response": tool_output}

    # fallback → LLM only
    response = agent.run(query)
    return {"response": response.content}