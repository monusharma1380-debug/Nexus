# Nexus: AI study partner for PDFs

Upload a PDF and study it with AI: explanations, translation, questions with page numbers, summaries, notes, exam questions, quizzes, flashcards and mind maps.

**Live demo:** add your Vercel link here

## Features
- Sign up and sign in, with a private PDF library and history
- Explain in Simple, Detailed, Exam or Real-life example style
- Answers in English, Hindi, Hinglish and other languages
- Listen, copy and download answers

## Tech stack
Flask, pypdf, Groq API, SQLAlchemy, SQLite (local), Neon Postgres (live), Vercel. UI designed with Google Stitch.

## Run locally (Windows, Python 3.11+)
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
.venv\Scripts\python app.py
```
Add your `GROQ_API_KEY` to `.env` before starting. Open http://127.0.0.1:5000.

## Environment variables
| Name | Purpose |
|---|---|
| `GROQ_API_KEY` | Access to the AI model |
| `SECRET_KEY` | Protects sign-in sessions (required when deployed) |
| `DATABASE_URL` | Neon Postgres connection (required when deployed) |

## Limits
- PDFs up to 100 pages; 25 MB locally, 4 MB when deployed
- Long page ranges are trimmed; each answer lists the pages used
- Scanned PDFs are not supported
- AI answers can be wrong. Check them against the PDF.

## Development note
Built with help from AI tools.

Add your GROQ_API_KEY to .env before starting. Open http://127.0.0.1:5000.

Environment variables
Name	Purpose
GROQ_API_KEY	Access to the AI model
SECRET_KEY	Protects sign-in sessions (required when deployed)
DATABASE_URL	Neon Postgres connection (required when deployed)
Limits
PDFs up to 100 pages; 25 MB locally, 4 MB when deployed
Long page ranges are trimmed; each answer lists the pages used
Scanned PDFs are not supported
AI answers can be wrong. Check them against the PDF.
Development note

Built with help from AI tools.

