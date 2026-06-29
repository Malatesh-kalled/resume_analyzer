# Resume Matcher

An AI-powered resume analyzer that compares your resume against a job description and returns a match score, skill gap analysis, and actionable recommendations.

Built with Python, Streamlit, and Google Gemini API.

![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red) ![Gemini](https://img.shields.io/badge/Google-Gemini_API-orange)

---

## What it does

- Upload your resume as a PDF
- Paste any job description
- Get back:
  - **Match score** (0–100%)
  - **Skills you already have** that the JD asks for
  - **Skills that are missing** from your resume
  - **Actionable advice** on what to learn or add to improve your chances

---

## Demo

> Live app: [your-app-name.streamlit.app](https://your-app-name.streamlit.app)

---

## Tech stack

| Layer | Technology |
|---|---|
| UI | Streamlit |
| AI Model | Google Gemini 2.5 Flash |
| PDF handling | Native base64 via Gemini API |
| Language | Python 3.8+ |
| Deployment | Streamlit Cloud |

---

## How it works

1. User uploads a PDF resume and pastes a job description
2. The app converts the PDF to base64 and sends it directly to the Gemini API — no PDF parsing library needed
3. A carefully structured prompt asks the model to extract JD requirements, check each against the resume, and return a JSON response
4. The app parses the JSON and renders the results in a clean Streamlit UI

No tool-calling loop is needed here — the model has all the information (PDF + JD) before the first call, so a single API call with structured JSON output is cleaner and faster.

---

## Local setup

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/resume-matcher.git
cd resume-matcher
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Add your Gemini API key**

Get a free key at [aistudio.google.com](https://aistudio.google.com).

Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_actual_key_here
```

> `.env` is listed in `.gitignore` — it will never be committed to GitHub.

**4. Run the app**
```bash
streamlit run resume_analyzer.py
```

Opens at `http://localhost:8501`

---

## Deploy to Streamlit Cloud

1. Push this repo to GitHub (without the `.env` file)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click **New app** → select this repo → set main file to `resume_analyzer.py`
4. Before deploying: **Advanced settings → Secrets** → paste:
```toml
GEMINI_API_KEY = "your_actual_key_here"
```
5. Click **Deploy**

---

## Project structure

```
resume-matcher/
├── resume_analyzer.py   # Main Streamlit app
├── requirements.txt     # Python dependencies
├── .gitignore           # Excludes .env from git
├── .env.example         # Template — copy to .env and add your key
└── README.md            # This file
```

---

## Requirements

```
streamlit
requests
python-dotenv
```

---

## Author

**Malatesh M Kalled**
[linkedin.com/in/malatesh-kalled](https://www.linkedin.com/in/malatesh-kalled) · [github.com/malateshkalled](https://github.com/malateshkalled)
