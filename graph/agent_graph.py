from langgraph.graph import StateGraph
from agents.planner import planner_node
from agents.executor import executor_node
from agents.reflector import reflection_node
from typing import TypedDict, List, Optional


class AgentState(TypedDict):
    input: str
    plan: List[str]
    step_index: int
    result: Optional[str]
    decision: Optional[str]


def should_continue(state):

    # safety limit
    if state["step_index"] >= len(state["plan"]):
        return "end"

    if state["decision"] == "complete":
        return "end"

    return "executor"


def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_node)
    graph.add_node("executor", executor_node)
    graph.add_node("reflector", reflection_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "executor")
    graph.add_edge("executor", "reflector")

    graph.add_conditional_edges(
        "reflector",
        should_continue,
        {
            "executor": "executor",
            "end": "__end__",
        },
    )
    return graph.compile()
