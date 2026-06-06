from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect to Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

# Store conversation history
messages = [
    {
        "role": "system",
        "content": """
You are a friendly AI assistant.
Answer clearly and naturally.
"""
    }
]

# Memory limit
MAX_MESSAGES = 10

# Request model
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):

    global messages

    # Store user message
    messages.append({
        "role": "user",
        "content": request.message
    })

    # Keep only last N messages
    if len(messages) > MAX_MESSAGES:
        messages = [messages[0]] + messages[-MAX_MESSAGES:]

         # Generate response
    response = client.chat.completions.create(
        model="llama3.2",
        messages=messages,
        temperature=0.7,
        max_tokens=100,
        top_p=0.9,
        extra_body={
            "top_k": 40
        }
    )

    assistant_reply = response.choices[0].message.content

    # Store assistant reply
    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })

    return {
        "reply": assistant_reply
    }