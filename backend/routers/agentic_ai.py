from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter(
    prefix="/agentic-ai",
    tags=["Agentic AI"]
)


class AgentTaskRequest(BaseModel):
    task: str


@router.post("/run")
def run_agent_task(request: AgentTaskRequest):

    if not request.task.strip():
        raise HTTPException(
            status_code=400,
            detail="Task cannot be empty"
        )

    try:
        from backend.agents.agent_graph import run_agent

        result = run_agent(request.task)
        result["task_type"] = str(result["task_type"])
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )