import os
import requests

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/n8n", tags=["n8n Automation"])


class N8NTaskRequest(BaseModel):
    task: str


@router.post("/execute")
def execute_n8n_task(request: N8NTaskRequest):

    webhook_url = os.getenv("N8N_WEBHOOK_URL")

    if not webhook_url:
        raise HTTPException(
            status_code=500,
            detail="n8n webhook URL is not configured"
        )

    if not request.task.strip():
        raise HTTPException(
            status_code=400,
            detail="Task cannot be empty"
        )

    try:
        response = requests.post(
            webhook_url,
            json={"task": request.task},
            timeout=30
        )

        response.raise_for_status()

        return {
            "message": "n8n workflow triggered successfully",
            "task": request.task,
            "n8n_response": response.json()
            if response.content else {}
        }

    except requests.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"n8n workflow request failed: {str(error)}"
        )