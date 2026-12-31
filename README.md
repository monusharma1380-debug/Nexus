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

## Deploy
On Vercel set `GROQ_API_KEY`, `SECRET_KEY` and `DATABASE_URL` (Neon pooled string).

## Limits
4 MB and 100 pages per PDF. Long ranges are trimmed (the answer lists pages used). No OCR. AI can be wrong.
