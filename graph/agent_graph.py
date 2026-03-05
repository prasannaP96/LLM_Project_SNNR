# graph/agent_graph.py

from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents.planner import planner_node
from agents.executor import executor_node


class AgentState(TypedDict):

    input: str
    plan: str
    output: str


def build_agent_graph():

    workflow = StateGraph(AgentState)

    workflow.add_node("planner", planner_node)
    workflow.add_node("executor", executor_node)

    workflow.set_entry_point("planner")

    workflow.add_edge("planner", "executor")
    workflow.add_edge("executor", END)

    return workflow.compile()