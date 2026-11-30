# Somaiya AI Counselor

An AI-powered university course guidance chatbot built for Somaiya Vidyavihar University, Mumbai, using Google Gemini, Python and Flask.

<!-- Add the deployed application URL here after deployment -->
<!-- Live Demo: https://your-deployed-app-url -->

<p align="center">
  <strong>AI-Powered Course Discovery | Gemini API | Flask | Python</strong>
</p>

## Overview

Somaiya AI Counselor is an AI-powered virtual university counselor designed to help prospective students explore courses and receive relevant academic guidance.

The application uses university course information stored in an Excel database and Google Gemini to generate conversational responses.

It also provides guidance on scholarships, anti-ragging policies, accessibility facilities and general university inquiries.

## Key Features

- **AI-Powered Counseling:** Conversational guidance using Google Gemini.
- **Course Discovery:** Retrieves university course information from an Excel database.
- **Course Recommendations:** Suggests relevant courses based on student interests.
- **Fee Information:** Formats course fee information into an understandable structure.
- **Scholarship Guidance:** Provides information about available scholarship categories and contacts.
- **Anti-Ragging Assistance:** Provides university and national anti-ragging contact information.
- **Accessibility Information:** Shares information about campus accessibility facilities.
- **Session Management:** Maintains individual chat sessions and warning counts.
- **Abusive Language Detection:** Includes a three-warning communication policy.
- **REST API:** Flask endpoints for chat communication and server health checks.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Google Gemini API | AI-powered responses |
| Flask | Backend web server |
| Flask-CORS | Cross-origin communication |
| Pandas | University course data processing |
| OpenPyXL | Excel data reading |
| HTML, CSS, JavaScript | Frontend interface |
| Python-dotenv | Environment variable management |

## Project Architecture

```text
                  STUDENT
                     |
                     v
                index.html
                     |
                     v
               Flask Backend
                chatbot.py
                     |
          +----------+----------+
          |                     |
          v                     v
    Excel Database         Gemini API
 somaiya_courses.xlsx     AI Responses
          |                     |
          +----------+----------+
                     |
                     v
              Chat Response
```

## Project Structure

```text
somaiya_bot/
│
├── chatbot.py              # Flask backend and Gemini integration
├── index.html              # Chatbot frontend
├── somaiya_courses.xlsx    # University course database
├── requirements.txt        # Python dependencies
├── .gitignore              # Excluded files
├── .env                    # Private API key (not committed)
└── README.md               # Project documentation
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rahuu7738/somaiya-ai-counselor
cd somaiya_bot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root directory:

```env
API_KEY=your_gemini_api_key
```

Obtain an API key through [Google AI Studio](https://aistudio.google.com/).

Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
python chatbot.py
```

The backend will start at:

`http://localhost:5000`

Open `index.html` in your browser to access the chatbot interface.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/chat` | Sends a message and receives an AI-generated response |
| GET | `/health` | Checks server status and loaded course count |

### Example Health Check

```http
GET http://localhost:5000/health
```

## Code Navigation Guide

Use this guide to quickly locate important implementation sections during development and technical interviews.

| Code Location | Implementation |
|---|---|
| [Lines 1–9](chatbot.py#L1-L9) | Imports and dependencies |
| [Lines 11–26](chatbot.py#L11-L26) | Environment configuration and Excel loading |
| [Lines 29–57](chatbot.py#L29-L57) | Course fee formatting |
| [Lines 59–69](chatbot.py#L59-L69) | Converting course data into text |
| [Lines 71–161](chatbot.py#L71-L161) | Gemini system instructions and counseling rules |
| [Lines 163–214](chatbot.py#L163-L214) | Abusive language detection |
| [Lines 216–237](chatbot.py#L216-L237) | Flask configuration and session management |
| [Lines 239–293](chatbot.py#L239-L293) | Main chat API, Gemini responses and error handling |
| [Lines 294–296](chatbot.py#L294-L296) | Health-check API |
| [Lines 298–308](chatbot.py#L298-L308) | Application startup |

### Important Development Areas

- To change AI behavior or counseling instructions: edit `SYSTEM_PROMPT`.
- To change university course information: update `somaiya_courses.xlsx`.
- To change fee formatting: edit `format_fees()`.
- To modify abuse detection: edit `ABUSIVE_WORDS` and `contains_abuse()`.
- To change chat session behavior: edit `get_session()`.
- To modify API request handling: edit `chat_endpoint()`.
- To modify the frontend: edit `index.html`.

## Future Enhancements

- Deploy the application for public access.
- Improve course search and filtering.
- Add student-specific conversation history.
- Introduce a more structured course recommendation system.
- Improve API security and production deployment configuration.

## Security

- API credentials are stored in environment variables.
- `.env` and virtual environment directories are excluded from version control.
- Never commit private credentials or API keys.

## Author

**Rahul Pal**

MSc Computer Science | Aspiring AI Engineer

[GitHub](https://github.com/YOUR_GITHUB_USERNAME) | [LinkedIn](https://www.linkedin.com/in/rahul-pal-99878b34b/)

---

*Developed as an academic project to explore AI-powered university counseling and conversational applications.*
