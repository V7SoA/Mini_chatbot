# Mini_chatbot
A Python-based LLM chatbot with conversation history management, contextual responses, and configurable parameters.
# Mini Chatbot 🤖

Mini Chatbot is a lightweight AI-powered chatbot built using Python. It maintains recent conversation history to provide context-aware responses and demonstrates the core concepts behind modern LLM applications.

This project was created to explore chatbot architecture, prompt engineering, message history management, and LLM integration.

---

## Features

- Interactive chatbot interface
- Conversation history support
- Context-aware responses
- Message memory (last N messages)
- Configurable model parameters
- Clean and simple architecture

---

## Technologies Used

- Python
- OpenAI API / LLM API
- JSON
- Requests

---

## How It Works

1. User sends a message.
2. Message is added to chat history.
3. Recent messages are retrieved.
4. System prompt and chat history are sent to the model.
5. AI generates a response.
6. Response is stored and displayed.

---

## Project Structure

```text
Mini-Chatbot-Python/
│
├── chatbot.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Core Concepts Demonstrated

### Conversation History

The chatbot stores recent messages and sends them with each request to maintain context.

### System Prompt

A system prompt defines the chatbot's behavior and response style.

### LLM Parameters

The project supports common generation parameters such as:

- Temperature
- Max Tokens
- Top-P
- Frequency Penalty
- Presence Penalty

### Context Management

Only recent messages are retained to reduce token usage while preserving conversation quality.

---

## Example Workflow

```text
User: What is Python?

Bot: Python is a high-level programming language...

User: Who created it?

Bot: Guido van Rossum created Python...
```

The chatbot understands that "it" refers to Python because previous messages are included in the conversation history.

---

## Future Improvements

- Web Interface (FastAPI)
- Long-Term Memory
- Vector Database Integration
- RAG Architecture
- Multiple Model Support
- Voice Input/Output
- User Authentication

---

## Learning Outcomes

This project demonstrates:

- LLM Integration
- Prompt Engineering
- Conversation Management
- API Communication
- Python Application Development

---

## Author

V
