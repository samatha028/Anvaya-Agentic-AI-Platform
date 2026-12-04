# # Anvaya Agentic AI Platform

An AI-powered platform designed to manage intelligent AI agents, orchestrate workflows, process business tasks, and automate operations using Agentic AI technologies.

## 🚀 Project Overview

Anvaya Agentic AI Platform helps organizations automate business processes through intelligent AI agents, workflow orchestration, task management, and AI-powered decision-making.

The platform combines modern backend technologies, an interactive frontend, Retrieval-Augmented Generation (RAG), and Agentic AI capabilities.

## ✨ Key Features

### 1. User Authentication
- User Registration and Login
- Secure Password Hashing
- JWT Access Token Authentication
- Protected User Profile API

### 2. AI Agent Management
- Create AI Agents
- View and Manage Agents
- Edit and Delete Agents
- Agent Status Management

### 3. Workflow Management
- Create and Manage Workflows
- Workflow Status Tracking
- Workflow-Based Task Management

### 4. Task Management
- Create and Manage Tasks
- Task Priority Management
- Workflow-Based Task Assignment

### 5. Execution Management
- Start Task Executions
- Track Execution Status
- Monitor Execution Results

### 6. AI/ML Integration
- AI-Based Task Classification
- Intelligent Task Processing

### 7. Retrieval-Augmented Generation (RAG)
- Document Processing
- Text Chunking
- Embedding Generation
- Vector Database Integration
- Context-Based Information Retrieval
- LLM Integration

### 8. Agentic AI with LangGraph
- AI Agent State Management
- Agent Workflow Orchestration
- Modular Agent Nodes
- Intelligent Task Processing

### 9. Automation Integration
- n8n Workflow Automation Integration

### 10. Dashboard
- Total Agents
- Total Workflows
- Total Tasks
- Total Executions
- Backend Connection Status

### 11. Docker Deployment
- Backend Docker Container
- Frontend Docker Container
- Nginx Configuration
- Containerized Application Deployment

## 🛠️ Technologies Used

**Backend**
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- JWT Authentication

**Frontend**
- React.js
- Vite
- JavaScript
- Axios
- HTML
- CSS

**AI & Machine Learning**
- LangChain
- LangGraph
- Sentence Transformers
- FAISS
- Retrieval-Augmented Generation (RAG)
- Large Language Model Integration

**Automation & Deployment**
- n8n
- Docker
- Docker Hub
- Nginx

**Testing & Version Control**
- Pytest
- Git
- GitHub

## 🏗️ Project Structure

```text
Enterprise_AI_Project/
│
├── backend/
│   ├── agents/
│   ├── rag/
│   ├── routers/
│   ├── models/
│   ├── database.py
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
│
├── tests/
├── data/
├── docs/
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12+
- Node.js 22+
- PostgreSQL
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/samatha028/Anvaya-Agentic-AI-Platform.git

cd Enterprise-Agentic-AI-Platform
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your database credentials in a local `.env` file.

Example:

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=enterprise_ai_db
```

Start the backend:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

API Documentation:

```text
http://localhost:8000/docs
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## 🐳 Docker Deployment

### Backend Docker Image

Run from the project root:

```bash
docker build -t enterprise-ai-backend .
```

Start backend container:

```bash
docker run -d --name enterprise-ai-container --env-file .env -p 8000:8000 enterprise-ai-backend
```

### Frontend Docker Image

Run from the frontend directory:

```bash
docker build -t enterprise-ai-frontend .
```

Start frontend container:

```bash
docker run -d --name enterprise-ai-frontend-container -p 3000:80 enterprise-ai-frontend
```

### Access the Application

Frontend:

```text
http://localhost:3000
```

Backend:

```text
http://localhost:8000
```

Swagger API Documentation:

```text
http://localhost:8000/docs
```

Health Check:

```text
http://localhost:8000/health
```

## 📊 Dashboard

The platform provides a centralized dashboard to monitor:

- Total AI Agents
- Total Workflows
- Total Tasks
- Total Executions
- Backend Application Status

## 🔐 Security Notes

- Keep database credentials in `.env`.
- Never commit `.env` or private API keys to GitHub.
- Use `.env.example` for sharing configuration templates.
- Configure production secrets securely before public deployment.

## 🎯 Project Goals

- Build intelligent enterprise automation solutions.
- Develop reusable AI agents.
- Automate business workflows.
- Integrate RAG-based knowledge retrieval.
- Implement Agentic AI orchestration.
- Provide scalable and maintainable application architecture.

## 👩‍💻 Author

**Anvaya Agentic AI Platform**

GitHub Repository:

https://github.com/samatha028/Anvaya-Agentic-AI-Platform

---

*Built with Python, FastAPI, React, PostgreSQL, LangGraph, RAG, and Docker.*


## System Architecture

![Anvaya Agentic AI Platform Architecture](screenshots/architecture.png)

## Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Agent Management
![Agents](screenshots/agents.png)

### Workflow Management
![Workflows](screenshots/workflows.png)

### Task Management
![Tasks](screenshots/tasks.png)

### Execution Tracking
![Executions](screenshots/executions.png)

### Agentic AI
![Agentic AI](screenshots/agentic-ai.png)

### RAG - Document Question Answering
![RAG](screenshots/rag.png)

### Settings
![Settings](screenshots/settings.png)
