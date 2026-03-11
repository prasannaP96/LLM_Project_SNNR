# LLM_Project_SNNR - Agentic AI DevOps Assistant

A sophisticated multi-agent AI system designed for DevOps automation and intelligent query processing using LangGraph and LLMs. This project implements an agentic workflow with planning, execution, and reflection capabilities to handle complex DevOps tasks.

**Current Branch:** `feature/new_agents`  
**Default Branch:** `main`

---

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Module Descriptions](#module-descriptions)
- [Development](#development)

---

## Overview

This agentic AI system implements a three-stage workflow:

1. **Planning** - Analyzes user queries and breaks them into actionable steps
2. **Execution** - Executes the planned steps using available DevOps tools
3. **Reflection** - Evaluates task completion and decides if further actions are needed

The system leverages LangGraph for orchestration and Groq LLMs for intelligent reasoning.

---

## Prerequisites

Before running this project, ensure you have:

- **Python** 3.8 or higher
- **pip** (Python package manager)
- **Virtual Environment** capability
- **Groq API Key** (obtain from https://console.groq.com)

---

## Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd LLM_Project_SNNR
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Verify installation:
```bash
pip list
```

---

## Configuration

### Step 1: Environment Setup

Create a `.env` file in the project root directory:

```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

### Step 2: Add API Keys

Edit the `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

**Note:** Keep your `.env` file secure and never commit it to version control.

---

## Running the Application

### Start the FastAPI Server

```bash
python app.py
```

The server will start on `http://localhost:8000`

**Output Example:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

---

## API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### 1. Health Check

**Endpoint:** `GET /health`

**Description:** Verify the agent system is running

**Response:**
```json
{
  "status": "Agent running"
}
```

#### 2. Run Agent Query

**Endpoint:** `POST /agent`

**Description:** Submit a query to the agentic system

**Request Body:**
```json
{
  "query": "Is this SQL valid: SELECT * FROM users WHERE id = 1"
}
```

**Response:**
```json
{
  "request_id": "550e8400-e29b-41d4-a716-446655440000",
  "response": "The SQL query is valid.",
  "plan": [
    "1. Validate SQL: SELECT * FROM users WHERE id = 1"
  ]
}
```

**Example Queries:**
- `"What time is it?"` → Uses `get_current_time` tool
- `"Check logs for errors"` → Uses `analyze_logs` tool
- `"Is this SQL valid: SELECT * FROM products"` → Uses `validate_sql` tool
- `"Check status of etl_pipeline DAG"` → Uses `airflow_dag_status` tool

---

## Project Structure

```
LLM_Project_SNNR/
├── app.py                      # FastAPI application entry point
├── config.py                   # Configuration and LLM setup
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create this)
├── README.md                   # Project documentation
├── agents/                     # Multi-agent system
│   ├── planner.py             # Query planning agent
│   ├── executor.py            # Task execution agent
│   └── reflector.py           # Reflection and evaluation agent
├── graph/                      # Agentic workflow orchestration
│   └── agent_graph.py         # LangGraph workflow definition
├── memory/                     # State and memory management
│   └── memory.py              # Message storage
├── tools/                      # Available tools for agents
│   ├── tools.py               # Tool implementations
│   └── tools_try.py           # Tool exploration/testing
└── __pycache__/               # Python cache (auto-generated)
```

---

## Module Descriptions

### Core Modules

#### **app.py** (FastAPI Application)
- **Purpose:** Entry point for the agentic AI system
- **Responsibilities:**
  - Exposes REST API endpoints using FastAPI
  - Handles HTTP requests from clients
  - Manages request/response lifecycle
  - Generates unique request IDs for tracking
- **Key Components:**
  - `AgentRequest` - Input schema (query string)
  - `AgentResponse` - Output schema (request_id, response, plan)
  - `/health` endpoint - Health check
  - `/agent` endpoint - Main agent execution endpoint
- **Dependencies:** FastAPI, Pydantic, LangGraph

#### **config.py** (Configuration & LLM Setup)
- **Purpose:** Centralizes configuration management
- **Responsibilities:**
  - Loads environment variables from `.env`
  - Configures and initializes the LLM (Groq)
  - Provides LLM instance to all agents
- **Key Functions:**
  - `get_llm()` - Returns configured ChatGroq LLM instance
- **Configuration:**
  - Model: `openai/gpt-oss-120b`
  - Temperature: 0 (deterministic responses)
  - API Provider: Groq

---

### Agent Modules

#### **agents/planner.py** (Planning Agent)
- **Purpose:** Decomposes complex queries into actionable steps
- **Responsibilities:**
  - Analyzes user input queries
  - Creates a step-by-step plan using available tools
  - Formats steps for downstream execution
- **Key Function:** `planner_node(state)`
  - Input: User query from state
  - Output: List of ordered steps
- **Available Tools Referenced:**
  - `get_current_time` - Retrieve system date/time
  - `analyze_logs` - Parse and extract errors from logs
  - `airflow_dag_status` - Check Airflow DAG execution status
  - `validate_sql` - Validate SQL query syntax
  - `data_quality_check` - Analyze CSV data quality
- **Prompt Strategy:** Few-shot examples to guide step creation

#### **agents/executor.py** (Execution Agent)
- **Purpose:** Executes planned steps using available tools
- **Responsibilities:**
  - Iterates through each step in the plan
  - Invokes appropriate tools based on step content
  - Collects tool execution results
  - Handles errors gracefully
- **Key Function:** `executor_node(state)`
  - Input: Execution plan and current step index
  - Output: Execution result and updated state
- **Configuration:**
  - Max iterations: 3 (prevents infinite loops)
  - Error handling: Enabled
  - Verbose logging: True
- **Tool Integration:** Uses `AgentExecutor` with LangChain

#### **agents/reflector.py** (Reflection Agent)
- **Purpose:** Evaluates task completion and determines next actions
- **Responsibilities:**
  - Assesses if user query is fully answered
  - Decides whether to continue execution or complete
  - Prevents unnecessary additional steps
- **Key Function:** `reflection_node(state)`
  - Input: Current execution result and plan progress
  - Output: Decision ("complete" or "continue") and updated state
- **Logic:**
  - Checks if step_index exceeds plan length
  - Analyzes result quality
  - Returns "complete" when done, "continue" for more steps

---

### Supporting Modules

#### **graph/agent_graph.py** (Workflow Orchestration)
- **Purpose:** Orchestrates the multi-agent workflow using LangGraph
- **Responsibilities:**
  - Defines the agent execution graph/flow
  - Routes between planner → executor → reflector
  - Manages state transitions
  - Implements loop-back logic if reflection suggests continuation
- **Workflow:**
  ```
  Input Query
      ↓
  Planner (generate steps)
      ↓
  Executor (run steps)
      ↓
  Reflector (evaluate)
      ↓
  Continue? → Yes → back to Executor
            → No  → Output Result
  ```
- **State Schema:**
  - `input` - User query
  - `plan` - List of steps
  - `step_index` - Current step number
  - `result` - Execution result
  - `decision` - Reflection decision

#### **memory/memory.py** (State Management)
- **Purpose:** Manages conversation history and state persistence
- **Responsibilities:**
  - Stores agent messages and interactions
  - Provides memory retrieval for context
  - Enables conversation continuity
- **Key Functions:**
  - `add_message(msg)` - Stores a message
  - `get_memory()` - Retrieves all stored messages
- **Storage:** In-memory list (can be replaced with database)

#### **tools/tools.py** (Tool Definitions)
- **Purpose:** Implements all available tools for agent use
- **Responsibilities:**
  - Provides tool implementations
  - Handles tool invocations
  - Returns tool results
- **Available Tools:**
  - `get_current_time()` - Returns current system time
  - `analyze_logs(file_path)` - Extracts errors/warnings from logs
  - `airflow_dag_status(dag_id)` - Checks DAG execution status
  - `validate_sql(query)` - Validates SQL syntax
  - `data_quality_check(csv_path)` - Analyzes CSV data quality
- **Dependencies:** LangChain tools framework

#### **tools/tools_try.py** (Tool Testing/Exploration)
- **Purpose:** Development and testing environment for tools
- **Responsibilities:**
  - Tests individual tool implementations
  - Validates tool output
  - Supports agent development

---

## Development

### Running Tests

```bash
# Test individual tools
python tools/tools_try.py

# Test API endpoints
curl http://localhost:8000/health
```

### Making Requests

#### Using cURL

```bash
curl -X POST http://localhost:8000/agent \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the current time?"}'
```

#### Using Python

```python
import requests

url = "http://localhost:8000/agent"
payload = {"query": "Is the SQL valid: SELECT * FROM users"}
response = requests.post(url, json=payload)
print(response.json())
```

### Debugging

Enable detailed logging:

```python
# In config.py or app.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## Requirements Summary

All dependencies are listed in `requirements.txt`:

- **FastAPI** - Web framework
- **Uvicorn** - ASGI server
- **LangGraph** - Agent orchestration
- **LangChain** - LLM framework
- **LangChain-Groq** - Groq LLM integration
- **Pydantic** - Data validation
- **python-dotenv** - Environment variables
- **Groq** - LLM API client
- **Pandas** - Data processing
- **SQLParse** - SQL parsing/validation

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `GROQ_API_KEY not found` | Create `.env` file with valid API key |
| `Port 8000 in use` | Change port in `app.py`: `uvicorn.run(app, port=8001)` |
| `Import errors` | Ensure virtual environment is activated |

---

## Contributing

When contributing to this project:

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -m "Add your changes"`
3. Push to branch: `git push origin feature/your-feature`
4. Open a Pull Request to `main`

---

## License

This project is licensed under the MIT License - see LICENSE file for details.

---

## Support

For issues, questions, or suggestions, please open an issue on the repository.
