# 100X Voice Bot - Stage 1 Assessment (Repository Bundle)

This repository contains a simple voice bot web app tailored for the 100X Stage 1 assessment.
It uses a browser-based SpeechRecognition (Web Speech API) for speech-to-text and OpenAI for the assistant replies.
Replies are converted to audio using gTTS and served from the server.

## Features
- Browser-based voice input (Chrome/Edge recommended)
- No API key required from end users — set `OPENAI_API_KEY` on the server/deployment environment
- Simple, accessible UI for non-technical test users
- Sample interview questions baked into the UI
- Quick deploy instructions for Render and Vercel included below

## Files
- `server.py` — Flask backend
- `templates/index.html` — Frontend
- `requirements.txt` — Python dependencies
- `.gitignore`, `Procfile` — helpers for deployment

## Setup (local)
1. Install Python 3.10+
2. `pip install -r requirements.txt`
3. Create a `.env` with:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
4. Run:
   ```
   python server.py
   ```
5. Open `http://localhost:5000` and test.

## Deploy to Render
1. Create a GitHub repo and push these files.
2. Sign in to Render.com and create a new Web Service connected to your repo.
3. Set the build command to: `pip install -r requirements.txt`
4. Set the start command to: `gunicorn server:app --bind 0.0.0.0:$PORT`
5. Add an environment variable `OPENAI_API_KEY` (do NOT commit keys to the repo).
6. Deploy and copy the provided URL for submission.

## Deploy to Vercel
Vercel focuses on Node/Serverless; for this Python app you can:
- Use Render (recommended) or Railway; or
- Containerize with Docker and deploy to services that accept containers.

## Personality / System Prompt
The assistant is instructed to "answer as the candidate" — you can customize the system prompt in `server.py`.
