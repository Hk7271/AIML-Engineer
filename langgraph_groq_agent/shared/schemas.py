from pydantic import BaseModel

class AnalyzeRequest(BaseModel):
    text: str

class AnalyzeResponse (BaseModel):
    tools_used: list[str]

    tool_results: list[str]

    final_analysis: str