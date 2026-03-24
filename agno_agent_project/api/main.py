from fastapi import FastAPI
from pydantic import BaseModel
from agent.agent import financial_agent

app = FastAPI()

class AnalyzeRequest(BaseModel):
    text: str

@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    result = financial_agent.run(request.text)

    tools_used = []
    tool_results = {}

    if result.tools:
        for tool in result.tools:
            tools_used.append(tool.tool_name)
            tool_results[tool.tool_name] = tool.result

    return{
        "analysis": result.content,
        "tools_used":tools_used,
        "tool_results":tool_results
    }