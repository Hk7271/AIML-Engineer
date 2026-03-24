from langgraph.graph import StateGraph, MessagesState
from langchain_core.messages import HumanMessage, AIMessage
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client,StdioServerParameters
from utils.llm import call_llm
import asyncio
import json
from datetime import datetime

def log_tool_call (tool_name, text, output):
    with open ("logs/tool_calls.log", "a") as f:

        f.write(
            f"{datetime.now()} | Tool: {tool_name} | Input: {text} | Output: {output}\n"
        )

async def call_mcp_tool(tool_name, text):

    async with stdio_client(
        StdioServerParameters(
            command="python",
            args=["mcp_server/server.py"]
        )
    ) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                {"text": text}
            )

            output = result.content[0].text

            log_tool_call(tool_name, text, output)

            return output
        
async def get_available_tools():

    async with stdio_client(
        StdioServerParameters(
            command="python",
            args=["mcp_server/server.py"]
        )
    ) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.list_tools()

            return [tool.name for tool in result.tools]


def agent_node(state: MessagesState):

    user_input = state["messages"][-1].content

    available_tools = asyncio.run(get_available_tools())

    decision_prompt = f"""
You are a financial analysis assistant.

User input:
{user_input}

Available MCP tools:
{available_tools}

Return ONLY JSON in this format:

{{ "tools": ["tool_name"] }}
"""

    llm_response = call_llm(decision_prompt)

    tools = []

    try:
        parsed = json.loads(llm_response)
        tools = parsed.get("tools", [])
    except:
        tools = []

    tool_results = []

    
    for tool in tools:
        result = asyncio.run(call_mcp_tool(tool, user_input))
        tool_results.append(result)

    synthesis_prompt = f"""
User Input:
{user_input}

Tool Results:
{tool_results}

Provide financial insight.
"""

    final_response = call_llm(synthesis_prompt)

    return {
        "messages": [AIMessage(content=final_response)],
        "tools_used": tools,
        "tool_results": tool_results
    }


graph = StateGraph(MessagesState)

graph.add_node("agent", agent_node)

graph.set_entry_point("agent")

agent_app = graph.compile()