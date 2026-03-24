from fastapi import FastAPI
from langchain_core.messages import HumanMessage
from agent.agent import agent_app
from shared.schemas import AnalyzeRequest, AnalyzeResponse

app = FastAPI()



@app.post("/analyze",response_model=AnalyzeResponse)
def analyze(data: AnalyzeRequest):

    result =  agent_app.invoke({
        "messages":[
            HumanMessage(content=data.text)
        ]
    })

    final_message = None
    for msg in reversed(result["messages"]):
        if msg.type == "ai":
            final_message = msg.content
            break
    return AnalyzeResponse(
    tools_used=result.get("tools_used", []),
    tool_results=result.get("tool_results", []),
    final_analysis=final_message
        )