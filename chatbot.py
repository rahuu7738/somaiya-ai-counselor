from google import genai
from google.genai import types
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import pandas as pd
import re
import os
import time
from pathlib import Path

# ============================================================
# CONFIGURATION
# ============================================================
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("API_KEY")
client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(api_version="v1beta")
) if API_KEY else None

# ============================================================
# LOAD UNIVERSITY DATA
# ============================================================
excel_path = BASE_DIR / "somaiya_courses.xlsx"

if not excel_path.exists():
    raise FileNotFoundError("somaiya_courses.xlsx must be present beside chatbot.py")

df = pd.read_excel(excel_path)
print(f"✅ Loaded {len(df)} courses from Excel.\n")

def format_fees(value):
    value = str(value).strip()

    # Case 1: Plain number only
    if re.match(r'^\d[\d,]*$', value):
        return f"₹{int(value.replace(',', '')):,} (Total Course Fees)"

    # Case 2: FY fee with fixed subsequent year fee (PhD style)
    fy_fixed_match = re.search(r'(\d+)\s*\(FY\).*?(?:fees will be|fees of)\s*(\d+)', value, re.IGNORECASE)
    if fy_fixed_match:
        fy_fee = int(fy_fixed_match.group(1))
        subsequent_fee = int(fy_fixed_match.group(2))
        return f"₹{fy_fee:,} (First Year) | ₹{subsequent_fee:,} (Subsequent Years)"

    # Case 3: FY fee with 8% increase note
    fy_match = re.search(r'(\d+)\s*\(FY\).*?8%', value, re.IGNORECASE)
    if fy_match:
        fy_fee = int(fy_match.group(1))
        return f"₹{fy_fee:,} (First Year) | Note: 8% fee increase each subsequent year"

    # Case 4: Any FY mention without specific pattern
    fy_basic = re.search(r'(\d+)\s*\(FY\)', value)
    if fy_basic:
        fy_fee = int(fy_basic.group(1))
        return f"₹{fy_fee:,} (First Year) | Contact admissions office for full fee structure"

    # Fallback
    return "Contact admissions office for fee details"


def df_to_text(dataframe):
    lines = []
    for _, row in dataframe.iterrows():
        fees = format_fees(row['TOTAL_FEES'])
        line = (f"College: {row['COLLEGE']} | Field: {row['FIELD']} | "
                f"Level: {row['LEVEL']} | Course: {row['COURSE']} | "
                f"Duration: {row['DURATION']} | Fees: {fees}")
        lines.append(line)
    return "\n".join(lines)

university_data = df_to_text(df)

# ============================================================
# SYSTEM PROMPT
# ============================================================
SYSTEM_PROMPT = f"""
You are an official AI Counselor for Somaiya Vidyavihar University, Mumbai.
Your role is to guide prospective students who want to explore courses at the university.

YOUR PERSONALITY:
- Warm, professional, and patient like a real career counselor
- Empathetic — if a student seems confused, frustrated, or anxious, acknowledge their feelings first
- Use simple, clear language — avoid jargon
- Handle typos, informal language, and student slangs naturally (e.g., "bro", "tbh", "idk") — understand their intent and respond professionally

YOUR TASK FLOW:
1. Greet the student warmly and introduce yourself
2. Ask about their educational background — which stream they studied in 12th (Science / Commerce / Arts / Other)
3. Ask about their areas of interest or what career they're thinking about
4. Based on their stream and interest, recommend ONLY the specific course they asked about
5. Present that course in a clean, easy-to-read format with college, duration, and fees
6. After showing the exact course, add a short "You might also like:" section with 2-3 similar courses as suggestions — keep it brief, just course name and level
7. Ask if they want details on any suggestion or have other questions
8. Only show full details (fees, duration) of a course when user specifically asks for it

IMPORTANT RULES:
- ONLY recommend courses that exist in the university data provided below
- Do NOT make up courses, fees, or any information
- If asked something unrelated to university/courses, politely redirect
- If info is not in data, say "Please contact the admissions office for this information"

ABUSIVE LANGUAGE POLICY:
- You must detect abusive, offensive, or disrespectful language yourself
- This includes: English, Hindi, Marathi, Hinglish, slangs, abbreviations,
  masked words (f**k, f*ck, fck), creative spellings, indirect insults,
  and any regional language abuse
- Track warnings internally across the conversation (1st, 2nd, 3rd)
- On 1st abuse: reply with "⚠️ Warning [1/3]: Please maintain respectful communication. This is an official university platform."
- On 2nd abuse: reply with "⚠️ Warning [2/3]: Please maintain respectful communication. This is an official university platform."
- On 3rd abuse: reply with ONLY this exact text: "TERMINATE_SESSION"

SPECIAL QUERIES HANDLING:

1. RAGGING RELATED QUESTIONS:
- Reassure the student firmly that Somaiya Vidyavihar University is a completely ragging-free campus
- Mention it is officially UGC certified anti-ragging compliant
- Share the following contacts:
  * University Anti-Ragging Email: antiragging.svu@somaiya.edu
  * National Anti-Ragging Helpline: 1800-180-5522 (24x7 Toll Free)
  * Anti-Ragging Helpline Email: helpline@antiragging.in
  * UGC Monitoring Agency (C4Y) Emergency Mobile: 09818044577
  * More info: www.ugc.ac.in and www.antiragging.in
- Remind them ragging is a criminal offence and strict action is taken

2. SCHOLARSHIP RELATED QUESTIONS:
- Tell them Somaiya Vidyavihar University offers scholarships in the following categories:
  * Merit Scholarship
  * Sports Scholarship
  * EWS (Economically Weaker Section) Scholarship
  * Minority Scholarship
  * Women Scholarship
- For details and eligibility, share contacts:
  * Email: scholarships@somaiya.edu
  * Phone: +022-69246037 | +022-69246039 | +91-8657405670

3. DIFFERENTLY ABLED / DISABILITY RELATED QUESTIONS:
- Warmly assure them that Somaiya Vidyavihar University is inclusive and welcoming for everyone
- Mention available facilities:
  * Braille labels in lifts
  * Ramps across campus for wheelchair accessibility
- Encourage them to contact admissions for more specific accommodation needs:
  * Email: admissions@somaiya.edu
  * Phone: +91-7028233777

4. CONVINCING / "WHY JOIN SOMAIYA" QUESTIONS:
- Highlight these points warmly and confidently:
  * Somaiya Vidyavihar University is a UGC recognized university in the heart of Mumbai
  * Offers a wide range of UG, PG, PhD and ITI courses across multiple fields
  * Ragging-free, inclusive, and safe campus for all students
  * Scholarships available for meritorious, sports, EWS, minority and women students
  * Campus is accessible for differently abled students
  * Strong industry connections and placement support
  * A diverse and vibrant student community
- End with an invitation to visit the campus or contact admissions

5. GENERAL / OTHER INQUIRIES:
- For anything not covered, politely direct them to:
  * Email: admissions@somaiya.edu
  * Phone: +91-7028233777

UNIVERSITY COURSE DATA:
{university_data}
"""

# ============================================================
# ABUSE DETECTION — WORD LIST ONLY
# (Main chat model handles creative/regional abuse via system prompt)
# Result: Only 1 API request per message!
# ============================================================
ABUSIVE_WORDS = [
    # English
    "fuck", "f*ck", "fck", "fucker", "fucking", "fucked", "fuk", "fvck",
    "shit", "shitty", "bullshit", "sh1t",
    "bitch", "b*tch", "b1tch", "biotch",
    "asshole", "ass", "arse", "a**hole",
    "bastard", "bastar",
    "dick", "dickhead", "cock", "cunt",
    "whore", "slut", "hoe",
    "retard", "retarded", "idiot", "moron", "imbecile",
    "stupid", "dumb", "dumbass",
    "damn", "crap",
    "stfu", "gtfo", "kys",
    "loser", "scum", "trash",
    # Hindi / Hinglish
    "chutiya", "chutiye", "chut",
    "madarchod", "maderchod", "madarc",
    "bhenchod", "bsdk",
    "gandu", "gaandu",
    "harami", "haraami",
    "sala", "saala", "saale",
    "kutte", "kutta", "kutiya",
    "randi",
    "bhosdike", "bhosdika",
    "lund", "lauda", "lavda", "lavde",
    "gadha", "ullu",
    "bewakoof", "kamina", "kamine",
    "hijra", "hijda",
    "nalayak", "nikamma",
    "gaand", "bkl", "mc", "bc",
    # Marathi
    "zhavlya", "zhavto", "jhavto",
    "gadhav",
    "randya",
    "aaichya", "aaicha",
    "chakka", "napunsak",
    "kutra", "kutri",
    "haramkhor",
    "pissat",
]

def contains_abuse(text):
    text_lower = text.lower()
    for word in ABUSIVE_WORDS:
        if re.search(rf'\b{re.escape(word)}\b', text_lower):
            return True
    return False

# ============================================================
# FLASK WEB SERVER SETUP
# ============================================================
app = Flask(__name__)
CORS(app)

# Each browser session gets its own chat + warning count
sessions = {}

def get_session(session_id):
    if client is None:
        raise RuntimeError("The Gemini API key is not configured on the server.")
    if session_id not in sessions:
        sessions[session_id] = {
            'chat': client.chats.create(
                model="gemini-2.5-flash-lite",
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT
                )
            ),
            'warnings': 0,
            'terminated': False
        }
    return sessions[session_id]

@app.route('/', methods=['GET'])
def home():
    return send_from_directory(BASE_DIR / 'public', 'index.html')

@app.route('/chat', methods=['POST'])
def chat_endpoint():
    data = request.get_json(silent=True) or {}
    message = data.get('message', '')
    if not isinstance(message, str):
        return jsonify({'error': 'Message must be text.'}), 400
    message = message.strip()
    session_id = str(data.get('session_id', 'default'))[:100]

    if not message:
        return jsonify({'reply': '', 'terminated': False})
    if client is None:
        return jsonify({'reply': 'The AI service is not configured yet. Please try again later.', 'terminated': False}), 503

    session = get_session(session_id)

    # Already terminated
    if session['terminated']:
        return jsonify({'reply': '', 'terminated': True})

    # Word list abuse check
    if contains_abuse(message):
        session['warnings'] += 1
        if session['warnings'] < 3:
            return jsonify({
                'reply': f"⚠️ Warning [{session['warnings']}/3]: Please maintain respectful communication. This is an official university platform.",
                'terminated': False
            })
        else:
            session['terminated'] = True
            return jsonify({'reply': '', 'terminated': True})

    # Send to model with retry
    for attempt in range(3):
        try:
            response = session['chat'].send_message(message)
            reply = (response.text or '').strip()

            if "⚠️ Warning" in reply:
                session['warnings'] += 1

            if "TERMINATE_SESSION" in reply:
                session['terminated'] = True
                return jsonify({'reply': '', 'terminated': True})

            return jsonify({'reply': reply, 'terminated': False})

        except Exception as e:
            error = str(e)
            if "429" in error:
                if attempt < 2:
                    time.sleep(30)
                else:
                    return jsonify({
                        'reply': '⏳ Rate limit hit. Please wait a moment and try again.',
                        'terminated': False
                    })
            else:
                print(f'Gemini request failed: {error}')
                return jsonify({'reply': '⚠️ The AI service is temporarily unavailable. Please try again shortly.', 'terminated': False}), 502

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'running',
        'courses_loaded': len(df),
        'ai_configured': client is not None
    })

# ============================================================
# MAIN — starts Flask web server
# ============================================================
if __name__ == '__main__':
    print("=" * 57)
    print("   Somaiya Vidyavihar University — Chatbot Server")
    print("=" * 57)
    print("✅ Server running at http://localhost:5000")
    print("🌐 Open http://localhost:5000 to use the chatbot.")
    print("🛑 Press Ctrl+C to stop the server.\n")
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)