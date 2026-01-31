# main.py
from typing import TypedDict
from langgraph.graph import StateGraph
from langgraph.constants import END
from gardrails import input_guardrail_node
from agents import router_agent, news_agent, scam_agent  # make sure all exist

class AgentState(TypedDict):
    input: str
    route: str
    response: str
    blocked: bool
    reason: str

# -----------------------
# Graph setup
# -----------------------
def input_decision(state):
    if state.get("blocked"):
        return "end"
    return "router"

graph = StateGraph(AgentState)

# Add nodes
graph.add_node("input_guard", input_guardrail_node)
graph.add_node("router", router_agent)
graph.add_node("news_agent", news_agent)
graph.add_node("scam_agent", scam_agent)

graph.set_entry_point("input_guard")

# Conditional edges
graph.add_conditional_edges(
    "input_guard",
    input_decision,
    {
        "router": "router",
        "end": END
    }
)

def router_decision(state):
    if state.get("route") == "news":
        return "news_agent"
    elif state.get("route") == "scam":
        return "scam_agent"
    else:
        return "news_agent"

graph.add_conditional_edges(
    "router",
    router_decision,
    {
        "news_agent": "news_agent",
        "scam_agent": "scam_agent"
    }
)

# End edges
graph.add_edge("news_agent", END)
graph.add_edge("scam_agent", END)

# Compile graph
compiled_graph = graph.compile()

# -----------------------
# Execute function
# -----------------------
def execute_graph(user_input: str) -> str:
    result = compiled_graph.invoke({"input": user_input})

    # If blocked, return reason
    if result.get("blocked"):
        return result.get("reason", "Input blocked")

    # Return response safely
    return result.get("response", "No response generated")
