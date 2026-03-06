from langchain_core.tools import tool
import datetime
import pandas as pd
import sqlparse


@tool
def get_current_time():
    """Get the current system date and time. Use this to check the current time or when you need to reference today's date."""
    return str(datetime.datetime.now())


@tool
def analyze_logs(log_text: str):
    """Analyze application logs and extract error and warning messages. 
    Input: the log text to analyze. 
    Output: count of errors and warnings with examples."""

    lines = log_text.split("\n")

    errors = [l for l in lines if "error" in l.lower()]
    warnings = [l for l in lines if "warning" in l.lower()]

    return {
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors[:5],
        "warnings": warnings[:5],
    }


@tool
def airflow_dag_status(dag_id: str):
    """Check the current execution status of an Airflow DAG. 
    Input: the DAG ID (e.g., 'etl_pipeline', 'sales_pipeline', 'data_quality'). 
    Output: returns 'success', 'running', 'failed', or 'not found'."""

    fake_status = {
        "sales_pipeline": "success",
        "etl_pipeline": "running",
        "data_quality": "failed",
    }

    return fake_status.get(dag_id, "DAG not found")


@tool
def validate_sql(query: str):
    """Validate the syntax of a SQL query. 
    Input: the complete SQL query string to validate (e.g., 'SELECT * FROM users WHERE id = 1'). 
    Output: returns whether the SQL syntax is valid or invalid."""

    try:
        parsed = sqlparse.parse(query)
        if parsed and str(parsed[0]).strip():
            return f"✓ SQL syntax is VALID. Query: {query}"
        return f"✗ SQL syntax is INVALID. Error: Empty or malformed query."
    except Exception as e:
        return f"✗ SQL validation error: {str(e)}"


@tool
def data_quality_check(csv_path: str):
    """Check CSV data quality"""

    df = pd.read_csv(csv_path)

    return {
        "rows": len(df),
        "nulls": df.isnull().sum().to_dict(),
        "duplicates": int(df.duplicated().sum()),
    }


TOOLS = [
    get_current_time,
    analyze_logs,
    airflow_dag_status,
    validate_sql,
    data_quality_check,
]