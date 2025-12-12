# 🤖 AI Job Agent

An agentic AI tool that:
- Reads LinkedIn job alert emails from a dedicated Gmail account
- Extracts job listings
- Deduplicates them across days
- Summarizes & ranks jobs
- Provides a multi-page Streamlit UI

## Features
- Inbox Reader (IMAP)
- Job Dashboard
- Persistent job memory

## Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```
Fill in the required values before running the app.

## Run
```bash
streamlit run app.py
