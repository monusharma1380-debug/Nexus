# Nexus: AI study partner for PDFs

Explain, translate, chat, summarize, make notes, exam questions, quizzes, flashcards and mind maps from a PDF. Flask, pypdf, Groq, SQLite / Neon Postgres.

## Run (Windows, Python 3.11+)
1. Copy `.env.example` to `.env` and add your `GROQ_API_KEY`.
2. Run:
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```

