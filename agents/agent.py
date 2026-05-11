"""Housing Assistant agent graph."""
import os
from typing import Literal
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_databricks import ChatDatabricks

from state import AgentState
from tools import query_genie, compute_isochrone, score_affordability, lookup_hazards, save_user_profile, set_alert


def inject_context(state: AgentState) -> AgentState:
    """Set env vars for CURRENT_USER_ID and CURRENT_SESSION_ID."""
    if state.get("user_id"):
        os.environ["CURRENT_USER_ID"] = state["user_id"]
    if state.get("session_id"):
        os.environ["CURRENT_SESSION_ID"] = state["session_id"]
    return state


def agent(state: AgentState) -> AgentState:
    """LLM decision node."""
    with open("agents/prompts/system.md") as f:
        system_prompt = f.read()
    
    llm = ChatDatabricks(model="databricks-claude-sonnet-4-5")
    tools = [query_genie, compute_isochrone, score_affordability, lookup_hazards, save_user_profile, set_alert]
    llm_with_tools = llm.bind_tools(tools)
    
    messages = state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": messages + [response]}


def should_continue(state: AgentState) -> Literal["tools", "end"]:
    """Route based on tool calls."""
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return "end"


def build_agent_graph():
    """Compile the StateGraph."""
    builder = StateGraph(AgentState)
    builder.add_node("inject_context", inject_context)
    builder.add_node("agent", agent)
    
    tools = [query_genie, compute_isochrone, score_affordability, lookup_hazards, save_user_profile, set_alert]
    tool_node = ToolNode(tools)
    builder.add_node("tools", tool_node)
    
    builder.add_edge("START", "inject_context")
    builder.add_edge("inject_context", "agent")
    builder.add_conditional_edges("agent", should_continue, {"tools": "tools", "end": END})
    builder.add_edge("tools", "agent")
    
    return builder.compile()


agent_graph = build_agent_graph()
