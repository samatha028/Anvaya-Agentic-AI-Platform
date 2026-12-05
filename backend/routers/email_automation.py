import os
import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

router = APIRouter(
    prefix="/email",
    tags=["Email Automation"]
)

class EmailRequest(BaseModel):
    to: EmailStr
    subject: str
    message: str

@router.post("/send")
async def send_email(request: EmailRequest):
    webhook_url = os.getenv("N8N_EMAIL_WEBHOOK_URL")

    if not webhook_url:
        raise HTTPException(
            status_code=500,
            detail="Email webhook URL is not configured"
        )

    payload = {
        "to": str(request.to),
        "subject": request.subject,
        "message": request.message
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(webhook_url, json=payload)
            response.raise_for_status()

        return {
            "success": True,
            "message": "Email workflow triggered successfully",
            "n8n_response": response.json()
        }

    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))