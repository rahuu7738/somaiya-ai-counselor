# Somaiya AI Counselor

An AI-powered course guidance chatbot for prospective students of Somaiya Vidyavihar University. Built with Python, Flask, Google Gemini, and a structured Excel course dataset.

<p align="center">
  <a href="https://render.com/deploy?repo=https://github.com/rahuu7738/somaiya-ai-counselor">
    <img src="https://render.com/images/deploy-to-render-button.svg" alt="Deploy to Render" />
  </a>
</p>

> **Live demo:** The public **Test Project** button will be added here after the first deployment is completed and the live URL is verified. Use the Deploy to Render button above to create the service.

## Overview

Somaiya AI Counselor provides a conversational interface for students exploring university courses. It uses course information stored in `somaiya_courses.xlsx` as context for Gemini-powered responses, and also answers predefined questions about scholarships, anti-ragging, accessibility, and admissions contacts.

## Key Features

- **AI-powered counseling** using Google Gemini.
- **Course discovery** grounded in the university course spreadsheet.
- **Fee formatting** for course fee information stored in the dataset.
- **University guidance** for scholarships, anti-ragging, accessibility, and admissions.
- **Per-session chat state** with a three-warning communication policy.
- **REST API** with chat and health-check endpoints.
- **Responsive chat interface** built with HTML, CSS, and JavaScript.
- **Production deployment setup** using Gunicorn and a Render Blueprint.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend application |
| Google Gemini API | Conversational AI |
| Flask | Web server and REST API |
| Gunicorn | Production WSGI server |
| Pandas / OpenPyXL | Read the Excel course dataset |
| HTML / CSS / JavaScript | Chat interface |
| python-dotenv | Local environment configuration |
| Render | Cloud hosting blueprint |

## Architecture

```text
Student browser
     |
     v
Flask serves index.html
     |
     v
POST /chat  --------------------> Google Gemini API
     |                                  ^
     v                                  |
Course context <--- somaiya_courses.xlsx
     |
     v
JSON response to browser

GET /health  ---> service status and course count
```

The frontend calls the relative `/chat` endpoint. This lets the same code work locally and on the deployed domain without hardcoding localhost or a separate API host.

## Project Structure

```text
somaiya-ai-counselor/
├── chatbot.py              # Flask routes, Gemini integration, sessions
├── index.html              # Responsive chat UI and browser-side API calls
├── somaiya_courses.xlsx    # Course dataset used as model context
├── requirements.txt        # Python dependencies, including Gunicorn
├── render.yaml             # Render service, start command, health check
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
.venv\\Scripts\\Activate.ps1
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

## Deploy to Render

1. Click the **Deploy to Render** button at the top of this README and sign in to Render.
2. Review the service created from `render.yaml`.
3. In the service's environment settings, add `API_KEY` with your Google Gemini API key. Do not put the key in GitHub or `render.yaml`.
4. Deploy the service and wait for the build to finish.
5. Open the Render service URL. Check that `/health` returns JSON with `"status":"running"` and `"ai_configured":true`.
6. Send a test message in the chat UI to verify Gemini responses.

After the public URL has been tested, replace the demo placeholder at the top of this README with:

```markdown
[![Test Project](https://img.shields.io/badge/Live%20Demo-Test%20Project-B7202E?style=for-the-badge)](YOUR_VERIFIED_RENDER_URL)
```

Free hosting may sleep when inactive, so the first request after a period of inactivity can take longer.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the chatbot frontend |
| POST | `/chat` | Accepts a message and returns a chatbot response |
| GET | `/health` | Returns service status, loaded course count, and AI configuration status |

Example health check:

```bash
curl https://YOUR_RENDER_SERVICE_URL/health
```

Example chat request:

```bash
curl -X POST https://YOUR_RENDER_SERVICE_URL/chat \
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
