from fastapi import FastAPI
from pydantic import BaseModel
from graph.agent_graph import build_graph
import uuid
import uvicorn

agent = build_graph()

app = FastAPI(
    title="Agentic AI API",
    version="1.0"
)

class AgentRequest(BaseModel):
    query: str


class AgentResponse(BaseModel):
    request_id: str
    response: str
    plan: list


@app.get("/health")
def health():
    return {"status": "Agent running"}


@app.post("/agent", response_model=AgentResponse)
def run_agent(request: AgentRequest):

    request_id = str(uuid.uuid4())

    initial_state = {
        "input": request.query,
        "plan": [],
        "step_index": 0,
        "result": None,
        "decision": None
    }

    # Invoke agent with recursion limit to prevent infinite loops
    result = agent.invoke(initial_state, config={"recursion_limit": 100})

    return AgentResponse(
        request_id=request_id,
        response=result.get("result", ""),
        plan=result.get("plan", [])
    )


# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000)