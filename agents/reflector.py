from langchain_core.prompts import ChatPromptTemplate
from config import get_llm

llm = get_llm()

reflection_prompt = ChatPromptTemplate.from_template(
"""
User Query:
{query}

Current Result:
{result}

Is the query fully answered?

Return ONLY:
complete
or
continue
"""
)


def reflection_node(state):
    # Filter plan to ensure consistency with executor
    plan = [p.strip() for p in state["plan"] if p.strip()]
    
    # Check if all tasks have been completed
    if state["step_index"] >= len(plan) or state["decision"] == "complete":
        state["decision"] = "complete"
    else:
        state["decision"] = "continue"

    return state