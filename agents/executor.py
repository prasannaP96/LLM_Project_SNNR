from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from config import get_llm
from tools.tools import TOOLS


llm = get_llm()

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", """You are a DevOps AI assistant. You have access to the following tools:
- get_current_time: Get the current system date and time
- analyze_logs: Analyze logs and extract errors and warnings
- airflow_dag_status: Check Airflow DAG execution status
- validate_sql: Validate SQL query syntax
- data_quality_check: Check CSV data quality

When the user asks about SQL validation, use the validate_sql tool with the exact SQL query.
When the user asks about DAG status, use the airflow_dag_status tool.
When the user asks about logs, use the analyze_logs tool.

Always use the appropriate tool to fulfill the user's request. Use tools whenever possible."""),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
)

agent = create_tool_calling_agent(llm, TOOLS, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=TOOLS,
    verbose=True,
    max_iterations=3,
    handle_parsing_errors=True,
)


def executor_node(state):
    # Filter out empty lines from plan and update state
    plan = [p.strip() for p in state["plan"] if p.strip()]
    step = state["step_index"]

    # If step index exceeds plan length, we're done
    if step >= len(plan):
        return {
            "result": "All steps completed",
            "step_index": step,
            "plan": plan,
            "decision": "complete"
        }

    # Execute current task
    current_task = plan[step]
    result = agent_executor.invoke({"input": current_task})

    return {
        "result": result["output"],
        "step_index": step + 1,
        "plan": plan,  # Update state with filtered plan
    }