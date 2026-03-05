from fastapi import FastAPI
from pydantic import BaseModel #
from graph.agent_graph import build_agent_graph
import uuid

agent = build_agent_graph()

app = FastAPI(
    title="Agentic AI API",
    version="1.0"
)

class AgentRequest(BaseModel):
    query: str


class AgentResponse(BaseModel):
    request_id: str
    response: str
    output: str



@app.get("/health")
def health():
    return {"status": "Agent running"}


@app.post("/agent", response_model=AgentResponse)
def run_agent(request: AgentRequest):

    request_id = str(uuid.uuid4())

    result = agent.invoke({
        "input": request.query
    })

    return AgentResponse(
        request_id=request_id,
        response=result["output"]
    )