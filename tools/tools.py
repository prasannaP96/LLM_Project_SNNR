# tools/tools.py

from langchain_core.tools import tool
import datetime


@tool
def get_current_time():
    """Returns system time"""
    return str(datetime.datetime.now())


@tool
def calculator(expression: str):
    """Evaluate math expression"""
    return str(eval(expression))


TOOLS = [get_current_time, calculator]
