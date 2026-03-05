# agents/planner.py

from config import get_llm
from memory.memory import add_step

llm = get_llm()


def planner_node(state):

    user_query = state["input"]

    prompt = f"""
    You are a planner agent.

    Break the task into steps.

    User Query:
    {user_query}

    Return execution steps.
"""

    response = llm.invoke(prompt)

    plan = response.content

    add_step(plan)

    state["plan"] = plan

    #print(state["plan"])

    return state