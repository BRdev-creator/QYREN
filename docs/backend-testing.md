# QYREN Backend Setup and Testing

This guide is for running the QYREN backend locally during development. Localhost is only for development; production deployment will use a hosted backend URL.

## Requirements

- Python 3.11 or newer
- Git
- An NVIDIA API key with access to the configured Nemotron model

The configured model is intentionally unchanged:

`nvidia/nemotron-3-nano-30b-a3b`

## 1. Get the project

Clone the repository and enter the backend directory:

```bash
git clone https://github.com/BRdev-creator/QYREN.git
cd QYREN/backend
```

## 2. Create a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use the environment's Python executable directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 3. Configure the NVIDIA API key

Copy `.env.example` to `.env` inside the `backend` directory.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

macOS / Linux:

```bash
cp .env.example .env
```

Edit `.env` and set your private key:

```env
NVIDIA_API_KEY=your_actual_key
QYREN_MODEL=nvidia/nemotron-3-nano-30b-a3b
NVIDIA_BASE_URL=https://integrate.api.nvidia.com/v1
FRONTEND_ORIGIN=http://localhost:5173
```

Never commit `.env`, paste the key into frontend code, or share it in screenshots or chat. The repository's `.gitignore` is intended to exclude this file.

## 4. Run backend tests

From the `backend` directory:

```bash
python -m pytest -q
```

The current API tests use a mocked model response for the chat success path. They do not require a live NVIDIA API key or make paid/provider inference requests.

If tests fail, keep the full terminal output and investigate the first failure before changing code.

## 5. Start the backend

From the `backend` directory:

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Open the health endpoint in a browser:

`http://127.0.0.1:8000/health`

Expected response:

```json
{"status":"ok","service":"qyren-api"}
```

The interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

## 6. Important development vs production note

- `127.0.0.1` and `localhost` are for local development on the machine running the backend.
- They are not the public QYREN website address.
- In production, deploy the backend to a hosting provider and configure the frontend to use that hosted API URL.
- Set `NVIDIA_API_KEY` as a secret environment variable in the backend hosting provider. Do not put it in frontend environment variables.
- Set `FRONTEND_ORIGIN` to the exact deployed frontend origin before launch.

## Current limitations

The backend foundation is still under development. Authentication, production rate limiting, persistent conversation storage, user-controlled long-term memory, streaming, monitoring, and deployment configuration are not complete. Do not expose an unprotected development API publicly.

The test file has been authored in GitHub but must be run locally; a commit does not mean the tests have passed.
