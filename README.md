# Anvaya Agentic AI Platform

An AI-powered platform designed to manage intelligent AI agents, orchestrate workflows, process business tasks, and automate operations using Agentic AI technologies.

## 🚀 Project Overview

Anvaya Agentic AI Platform helps organizations automate business processes through intelligent AI agents, workflow orchestration, task management, and AI-powered decision-making.

The platform combines modern backend technologies, an interactive frontend, Retrieval-Augmented Generation (RAG), Agentic AI capabilities, and workflow automation.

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
- FAISS Vector Database Integration
- Context-Based Information Retrieval
- LLM Integration
- Knowledge Base Question Answering

### 8. Agentic AI with LangGraph
- AI Agent State Management
- Agent Workflow Orchestration
- Modular Agent Nodes
- Intelligent Task Processing
- Business Action Integration

### 9. Automation Integration
- n8n Workflow Automation Integration
- Gmail Email Automation
- Automated Email Sending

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

### Backend
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Neon PostgreSQL (Cloud Database)
- Pydantic
- JWT Authentication

### Frontend
- React.js
- Vite
- JavaScript
- Axios
- HTML
- CSS

### AI & Machine Learning
- LangChain
- LangGraph
- Sentence Transformers
- FAISS
- Retrieval-Augmented Generation (RAG)
- Large Language Model Integration
- Scikit-learn

### Automation & Deployment
- n8n
- Gmail API
- Docker
- Nginx
- Render (Backend Deployment)
- Vercel (Frontend Deployment)

### Testing & Version Control
- Pytest
- Git
- GitHub

## 🏗️ Project Structure

```text
Anvaya-Agentic-AI-Platform/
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
├── screenshots/
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.12+
- Node.js 22+
- PostgreSQL or Neon PostgreSQL
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/samatha028/Anvaya-Agentic-AI-Platform.git

cd Anvaya-Agentic-AI-Platform
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your database credentials and required application settings in a local `.env` file using `.env.example` as a reference.

Start the backend:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

http://localhost:5173

## 🐳 Docker Deployment

### Backend Docker Image

Run from the project root:

```bash
docker build -t anvaya-backend .
```

Start backend container:

```bash
docker run -d --name anvaya-backend-container --env-file .env -p 8000:10000 anvaya-backend
```

### Frontend Docker Image

Run from the frontend directory:

```bash
docker build -t anvaya-frontend .
```

Start frontend container:

```bash
docker run -d --name anvaya-frontend-container -p 3000:80 anvaya-frontend
```

### Access the Application

Frontend:

http://localhost:3000

Backend:

http://localhost:8000

Swagger API Documentation:

http://localhost:8000/docs

Health Check:

http://localhost:8000/health

## ☁️ Cloud Deployment

### Backend
- Platform: Render
- Database: Neon PostgreSQL

### Frontend
- Platform: Vercel

### Automation
- Platform: n8n
- Email Integration: Gmail API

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
- Configure production secrets securely before deployment.

## 🎯 Project Goals

- Build intelligent enterprise automation solutions.
- Develop reusable AI agents.
- Automate business workflows.
- Integrate RAG-based knowledge retrieval.
- Implement Agentic AI orchestration.
- Provide scalable and maintainable application architecture.

## 🏗️ System Architecture

Anvaya Agentic AI Platform integrates the React frontend, FastAPI backend, PostgreSQL database, Agentic AI, RAG pipeline, and n8n automation workflows.

![Anvaya System Architecture](screenshots/architecture.png)

## 📸 Project Screenshots

### Agentic AI

![Agentic AI](screenshots/agentic-ai.png)

### Knowledge Base - RAG

![RAG](screenshots/rag.png)

## 👩‍💻 Author

**Anvaya Agentic AI Platform**

GitHub Repository:

https://github.com/samatha028/Anvaya-Agentic-AI-Platform

Built with Python, FastAPI, React, PostgreSQL, LangGraph, RAG, n8n, and Docker.
