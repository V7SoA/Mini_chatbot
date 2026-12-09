# Mini Chatbot — FastAPI + Ollama

A minimal Python chatbot API that connects to a locally running Ollama model through Ollama's OpenAI-compatible API. It demonstrates request validation, model invocation, system prompting, and short-term conversation context.

## Current status

Local development project. It is **not cloud-deployable as configured** because the backend calls Ollama at `http://localhost:11434/v1`. In a hosted container, localhost refers to that container, not your personal computer. A hosted model endpoint or separately hosted Ollama service is required before deployment.

## Architecture

```text
Client
  |
  | POST /chat  { "message": "..." }
  v
FastAPI
  |
  | append message to process-wide history
  | keep recent messages
  v
OpenAI-compatible Python client
  |
  | base_url = http://localhost:11434/v1
  v
Local Ollama server
  |
  | model = llama3.2
  v
Assistant response -> JSON
```

## Technology

- Python
- FastAPI
- Pydantic request validation
- OpenAI Python SDK (used with Ollama's compatible endpoint)
- Ollama
- Llama 3.2

## Run locally

1. Install Ollama and download the model:

```bash
ollama pull llama3.2
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS / Linux
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install fastapi uvicorn openai pydantic
```

4. Start Ollama, then start the API:

```bash
uvicorn main:app --reload
```

API documentation: `http://127.0.0.1:8000/docs`.

## API

### `POST /chat`

Request:

```json
{
  "message": "Explain Python lists."
}
```

Response:

```json
{
  "reply": "..."
}
```

## Authentication and security audit

**There is no authentication or authorization in the current source.** The API does not define registration/login routes, password storage, session cookies, JWT issuance/verification, API-key checks, or role-based access control.

The request flow is:

1. FastAPI parses the request body into the Pydantic `ChatRequest` model.
2. The route appends the user's message to a module-level Python list.
3. It sends the retained messages to the Ollama-compatible chat completion endpoint.
4. It appends the assistant response and returns it.

The module-level `messages` list is shared by every caller of this process. It is not private per user, not durable across restarts, and not safe for a multi-user public deployment. The current code also configures permissive CORS (`allow_origins=["*"]`) and has no explicit request length/rate limits.

## Engineering improvements before public deployment

- Replace process-global chat history with per-session storage.
- Add authentication only if user accounts are needed; enforce authorization on every protected route.
- Restrict CORS to the actual frontend origin.
- Add request length limits, rate limiting, timeouts, and safe error handling.
- Configure the model endpoint through environment variables instead of hard-coding localhost.
- Add automated API tests.
- Use a hosted inference endpoint or a separately managed Ollama deployment for cloud hosting.

## Author

Vishalakshi Amale
