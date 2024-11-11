# AI Chatbot API

Django REST API wrapping **OpenAI GPT-4** with configurable system prompts, conversation history, and session tracking.

## Features
- Configurable system prompts (stored in DB)
- Multi-turn conversation support
- Token usage tracking
- Customer session management
- Test/quiz result storage

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/ask` | Send message to GPT |
| POST | `/api/customer_info` | Save customer info |
| POST | `/api/test_result` | Save test results |

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env  # Add your OpenAI API key
python manage.py migrate
python manage.py runserver
```
