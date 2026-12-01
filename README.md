# Somaiya AI Counselor

**Project Type: NLP-Based Conversational Chatbot**

An NLP-based AI course guidance chatbot for prospective students of Somaiya Vidyavihar University. It processes natural-language student queries and generates conversational course guidance using Google Gemini, with Python, Flask, and a structured Excel course dataset.

<p align="center">
  <a href="https://somaiya-ai-counselor.vercel.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Test%20Project-B7202E?style=for-the-badge" alt="Test Project — Live Demo" />
  </a>
  &nbsp;
  <a href="https://vercel.com/new">
    <img src="https://img.shields.io/badge/Deploy%20with-Vercel-black?style=for-the-badge&logo=vercel" alt="Deploy to Vercel" />
  </a>
</p>

**Live Demo:** [https://somaiya-ai-counselor.vercel.app/](https://somaiya-ai-counselor.vercel.app/)

## Overview

Somaiya AI Counselor is an NLP-based conversational project that lets students explore university courses using natural-language queries. It uses course information stored in `somaiya_courses.xlsx` as context for Gemini-powered responses, and also answers predefined questions about scholarships, anti-ragging, accessibility, and admissions contacts.

## Key Features

- **NLP-based conversational interface** for understanding and responding to student queries in natural language.
- **AI-powered counseling** using Google Gemini for natural-language response generation.
- **Course discovery** grounded in the university course spreadsheet.
- **Fee formatting** for course fee information stored in the dataset.
- **University guidance** for scholarships, anti-ragging, accessibility, and admissions.
- **Per-session chat state** with a three-warning communication policy.
- **REST API** with chat and health-check endpoints.
- **Responsive chat interface** built with HTML, CSS, and JavaScript.
- **Serverless deployment** using Vercel's Python runtime and the repository's `vercel.json` configuration.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend application |
| Google Gemini API | Conversational AI |
| Flask | Web server and REST API |
| Pandas / OpenPyXL | Read the Excel course dataset |
| HTML / CSS / JavaScript | Chat interface |
| python-dotenv | Local environment configuration |
| Vercel Python runtime | Hosts the Flask WSGI application as a serverless function |
| Vercel CDN | Serves the static frontend from `public/` |

## Architecture

```text
Student browser
     |
     +---- GET / ----------------------> Vercel CDN
     |                                    public/index.html
     |
     +---- POST /chat ----------------> Vercel Python Function
     |                                    index.py -> chatbot.py
     |                                         |
     |                                         +----> Google Gemini API
     |                                         |
     |                                         +----> somaiya_courses.xlsx
     |                                                (bundled with function)
     |<---------------- JSON reply ---------------+
     |
     +---- GET /health ---------------> Flask health endpoint
```

On Vercel, `public/index.html` is served by the CDN while `/chat` and `/health` are handled by the Flask application. Locally, Flask serves `public/index.html` through its `/` route. Both use the same origin and the frontend posts to the relative `/chat` path.

The frontend calls the relative `/chat` endpoint, so the same UI works locally and on the deployed domain without hardcoding a backend URL.

## Project Structure

```text
somaiya-ai-counselor/
├── chatbot.py              # Flask routes, Gemini integration, sessions
├── index.html              # Local copy of the responsive chat UI
├── somaiya_courses.xlsx    # Course dataset used as model context
├── requirements.txt        # Python runtime dependencies
├── index.py                # Vercel entry point exposing the Flask app
├── vercel.json             # Function region, dataset inclusion, timeout
├── public/index.html       # Frontend served by Vercel's CDN
├── .gitignore              # Excludes secrets and local environment
└── README.md               # Project documentation
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/rahuu7738/somaiya-ai-counselor.git
cd somaiya-ai-counselor
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project root:

```env
API_KEY=your_gemini_api_key
```

Get a key from [Google AI Studio](https://aistudio.google.com/). Never commit `.env`, paste the key into source code, or share it publicly.

### 5. Start the application

```bash
python chatbot.py
```

Open [http://localhost:5000](http://localhost:5000). Flask serves the interface and API from the same origin.

## Deploy to Vercel (Free Hobby plan)

1. Open [Vercel New Project](https://vercel.com/new) and sign in with GitHub.
2. Import `rahuu7738/somaiya-ai-counselor`.
3. Keep the detected Flask framework and default build settings. Do not add a custom build or start command.
4. Add an Environment Variable named `API_KEY` with your Google Gemini API key. Never put the key in GitHub or the README.
5. Click **Deploy** and wait for the build to finish.
6. Open the generated `*.vercel.app` URL. Check `/health` returns `status: running` and `ai_configured: true`.
7. Send a test message in the chat UI to verify Gemini responses.

The Vercel Hobby plan is free for personal, non-commercial projects within its usage limits. It is suitable for a student portfolio demo, not a commercial production service. Review [Hobby plan limits](https://vercel.com/docs/plans/hobby) before sharing it widely. If Vercel asks for a payment method or upgrade, do not pay; stop and check the prompt.

The live **Test Project** badge above opens the deployed chatbot. The demo has been checked using the health endpoint and a successful chat request.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the chatbot frontend |
| POST | `/chat` | Accepts a message and returns a chatbot response |
| GET | `/health` | Returns service status, loaded course count, and AI configuration status |

Example health check:

```bash
curl https://YOUR_VERCEL_URL/health
```

Example chat request:

```bash
curl -X POST https://YOUR_VERCEL_URL/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"I studied Science. What courses can I explore?","session_id":"demo-session"}'
```

## Code Navigation Guide

| File / Function | What to understand or modify |
|---|---|
| `chatbot.py` — configuration | Environment variables and Gemini client |
| `format_fees()` | How fee values are formatted |
| `df_to_text()` | How spreadsheet rows become course context |
| `SYSTEM_PROMPT` | Counselor role, response rules, and university guidance |
| `ABUSIVE_WORDS` / `contains_abuse()` | Basic word-list moderation |
| `get_session()` | Per-browser conversation state |
| `home()` | Serves the frontend page |
| `chat_endpoint()` | Validates requests and communicates with Gemini |
| `health()` | Deployment health check |
| `index.html` | UI styling, chat interactions, and relative API URL |
| `somaiya_courses.xlsx` | Course records used by the chatbot |

## Security and Deployment Notes

- Keep the Gemini API key in a local `.env` file or the hosting provider's secret environment variables.
- The repository ignores `.env`, virtual environments, and Python cache files.
- The app returns a generic error to the browser rather than exposing raw provider exceptions.
- The in-memory session store is suitable for a small demo, not a horizontally scaled production service. Multiple instances or restarts will not share/persist conversations.
- The course dataset should be checked for accuracy and updated by the project maintainer.

## Future Enhancements

- Persist conversations using a database.
- Add structured course filters and deterministic course lookup.
- Add automated backend tests and request rate limiting.
- Add analytics for unanswered student questions.
- Improve deployment monitoring and production session storage.

## Author

**Rahul Pal**  
MSc Computer Science | Aspiring AI Engineer

[GitHub](https://github.com/rahuu7738) · [LinkedIn](https://www.linkedin.com/in/rahul-pal-99878b34b/)

---

*Academic project exploring AI-powered university counseling and conversational applications.*
