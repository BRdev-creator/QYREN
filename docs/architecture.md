# QYREN V1.0 — Initial Architecture

## Product goal
QYREN is a conversational AI companion. The first release prioritizes conversation quality, consistency, and a calm user experience. It is not a general-purpose autonomous task executor.

## System overview

~~~text
Browser (React + TypeScript)
          |
          | HTTP / JSON
          v
FastAPI backend
          |
          | OpenAI-compatible client
          v
NVIDIA hosted inference API
          |
          v
Nemotron model
~~~

## Current foundation
- React + TypeScript + Vite frontend.
- FastAPI health and chat endpoints.
- NVIDIA-hosted inference through the OpenAI-compatible API.
- QYREN system personality prompt.
- Environment-based configuration; API key remains server-side.
- Request limits for message count and message length.

## Planned, not implemented
1. Streaming responses.
2. Secure user accounts and authentication.
3. Conversation persistence.
4. User-controlled long-term memory with view, edit, and delete controls.
5. Database layer (PostgreSQL; vector search only if evaluations justify it).
6. Rate limiting, abuse prevention, monitoring, and production deployment.
7. Evaluation suite for helpfulness, consistency, safety, latency, and cost.

## Engineering rules
- Never expose the NVIDIA API key in frontend code.
- Never commit real .env files.
- Treat browser-supplied conversation history as untrusted input.
- Add authentication and per-user authorization before storing private conversations.
- Memory must be transparent and user-controlled.
- Verify the selected NVIDIA model identifier and availability before deployment.

## Local development
Run the backend from backend/ and the frontend from frontend/. See the root README for commands.
