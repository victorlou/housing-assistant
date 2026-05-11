"""Agent state definition."""

from langgraph.graph import MessagesState
from typing import Optional


class AgentState(MessagesState):
    """Housing Assistant agent state."""
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    suburb_results: Optional[list[dict]] = None
    user_constraints: Optional[dict] = None
