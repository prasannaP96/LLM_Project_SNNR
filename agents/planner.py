from langchain_core.prompts import ChatPromptTemplate
from config import get_llm

llm = get_llm()

planner_prompt = ChatPromptTemplate.from_template(
"""
You are a DevOps AI planner.

Break the user query into concrete, actionable steps that map directly to available tools.

Available tools and their usage:
- get_current_time: Use when asking for current date/time
- analyze_logs: Use when analyzing application logs for errors/warnings
- airflow_dag_status: Use with a DAG ID (like 'etl_pipeline') to check if it's running
- validate_sql: Use with the exact SQL query to check if syntax is valid
- data_quality_check: Use with a CSV file path to check data quality

User Query:
{query}

Create numbered steps that directly use these tools. If SQL is mentioned, include the full SQL query in the step.
If a DAG is mentioned, use the specific DAG name. Format each step clearly and concisely.

Example:
Query: "Is this SQL valid: SELECT * FROM users WHERE id = 1"
Steps:
1. Validate SQL: SELECT * FROM users WHERE id = 1
"""
)


def planner_node(state):

    query = state["input"]

    chain = planner_prompt | llm

    response = chain.invoke({"query": query})

    plan = response.content.split("\n")

    return {
        "plan": plan,
        "step_index": 0,
    }