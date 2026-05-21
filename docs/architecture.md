# System Architecture

## Main Flow

Telegram User
-> Telegram Bot API
-> FastAPI Webhook
-> AI Orchestrator
-> OpenRouter API
-> AI Response
-> Telegram Reply

---

## Agent Responsibilities

### Reviewer Agent
- Grammar correction
- Sentence improvement
- Error detection

### Sensei Agent
- Grammar explanation
- Vocabulary explanation
- Nuance explanation

### Quiz Agent
- Generate practice questions
- Generate JLPT exercises

---

## Design Principles

- Modular architecture
- Async-first design
- Structured JSON responses
- Separated prompts
- Reusable services

---

## Future Plans

- Voice support
- Long-term memory
- Adaptive learning
- Real multi-agent execution
- RAG knowledge system