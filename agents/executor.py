from config import get_llm
from tools.tools import TOOLS
from memory.memory import add_message

from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate

# -------------------
# Load LLM
# -------------------
llm = get_llm()


# -------------------
# Agent Prompt
# -------------------
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an intelligent execution agent."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)


# -------------------
# Tool Calling Agent
# -------------------
agent = create_tool_calling_agent(
    llm=llm,
    tools=TOOLS,
    prompt=prompt
)
print(agent)

agent_executor = AgentExecutor(
    agent=agent,
    tools=TOOLS,
    verbose=True
)

print(agent_executor)
# -------------------
# Executor Node
# -------------------
def executor_node(state):

    query = state["input"]
    plan = state["plan"]

    execution_prompt = f"""
Execute this plan:

{plan}

User Request:
{query}
"""

    result = agent_executor.invoke({
        "input": execution_prompt
    })

    output = result["output"]

    add_message(output)

    state["output"] = output

    return state


from langchain_core.prompts import ChatPromptTemplate


# # -------------------------
# # Create Prompt Template
# # -------------------------
# execution_prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an AI execution agent that executes plans step by step."),
#     ("human",
#      """
# Execute this plan:

# {plan}

# User Request:
# {query}
# """)
# ])

# def executor_node(state):

#     query = state["input"]
#     plan = state["plan"]

#     # Format prompt
#     prompt = execution_prompt.invoke({
#         "plan": plan,
#         "query": query
#     })

#     # Call LLM
#     response = llm.invoke(prompt)

#     return {
#         "output": response.content
#     }