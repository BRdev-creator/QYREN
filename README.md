# QYREN

QYREN is a web-based conversational AI companion focused on natural, supportive, honest conversation.

## Status
Foundation scaffold for V1.0. Not production-ready.

## Stack
- Frontend: React, TypeScript, Vite
- Backend: Python, FastAPI
- Inference: NVIDIA-hosted OpenAI-compatible API
- Memory: planned, not yet implemented
- Hosting: hybrid development and cloud deployment

## Local setup

### Backend
From the repository root:

~~~bash
cd backend
python -m venv .venv
~~~

Activate the environment:
- Windows PowerShell: .venv\Scripts\Activate.ps1
- macOS/Linux: source .venv/bin/activate

Install dependencies:

~~~bash
pip install -r requirements.txt
~~~

Copy backend/.env.example to backend/.env and add your NVIDIA API key locally. Then, from backend/:

~~~bash
uvicorn app.main:app --reload
~~~

Health check: http://127.0.0.1:8000/health

### Frontend
In another terminal:

~~~bash
cd frontend
npm install
npm run dev
~~~

## Secrets
Never commit API keys, passwords, or private environment files. The real .env file is ignored by Git.

## Limitations
Authentication, rate limiting, persistent conversations, long-term memory, streaming, monitoring, and production deployment are not implemented. Add these before public release.

See docs/architecture.md for the initial design.
