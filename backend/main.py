from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routers import users
from backend.routers import agents
from backend.routers import workflows
from backend.routers import tasks
from backend.routers import executions
from backend.routers import ai_ml
from backend.routers import agentic_ai
from backend.routers import n8n
from backend.routers import email_automation

from backend.database import Base, engine
from backend import (
    models,
    agent_models,
    workflow_models,
    task_models,
    execution_models
)
from backend.routers import rag

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Anvaya Agentic AI Platform",
    description="Anvaya Agentic AI Platform - Intelligent Automation, Agentic AI, RAG and Workflow Automation API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    
allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "https://enterprise-agentic-ai-platform-iit78b5ti-enterprise-ai-project.vercel.app",
    "https://enterprise-agentic-ai-platform-bice.vercel.app"
],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)



app.include_router(users.router)
app.include_router(agents.router)
app.include_router(workflows.router)
app.include_router(tasks.router)
app.include_router(executions.router)
app.include_router(ai_ml.router)
app.include_router(rag.router)
app.include_router(agentic_ai.router)
app.include_router(n8n.router)
app.include_router(email_automation.router)        

@app.get("/")
def home():
    return {
        "message": "Welcome to Anvaya Agentic AI Platform",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
