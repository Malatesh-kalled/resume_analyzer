import streamlit as st
import requests
import base64
import json
import os
from dotenv import load_dotenv

# Load from .env when running locally
load_dotenv()

# Works locally (.env) and on Streamlit Cloud (secrets manager)
api_key = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY", "")

st.set_page_config(page_title="Resume Matcher", page_icon="📄", layout="centered")

st.title("Resume matcher")
st.caption("Upload your resume and paste a job description to see your match score and gaps.")

# --- Two columns: PDF upload + JD text ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Resume (PDF)**")
    uploaded_file = st.file_uploader("", type=["pdf"], label_visibility="collapsed")

with col2:
    st.markdown("**Job description**")
    jd_text = st.text_area("", placeholder="Paste the full job description here...",
                           height=200, label_visibility="collapsed")

# --- Analyze button ---
analyze = st.button("Analyze match", type="primary", use_container_width=True)

if analyze:
    if not api_key:
        st.error("Gemini API key not found. Add it to your .env file locally or Streamlit Cloud secrets.")
        st.stop()
    if not uploaded_file:
        st.error("Upload your resume PDF first.")
        st.stop()
    if not jd_text.strip():
        st.error("Paste the job description first.")
        st.stop()

    # Convert PDF to base64
    pdf_bytes = uploaded_file.read()
    pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

    prompt = f"""You are an expert resume analyst and career coach.

You will receive a resume as a PDF and a job description. Read both carefully.

Your job:
1. Extract every skill, tool, technology, qualification, and experience mentioned in the job description.
2. Check each one against the resume — is it present or missing?
3. Give an honest match score from 0-100 based on how many JD requirements are met.
4. Give 3-5 specific, actionable advice items the candidate should act on to improve their chances.

Be generous in recognizing skills — if the resume shows equivalent experience even if worded differently, count it as present.

Return ONLY a valid JSON object. No preamble, no explanation, no markdown fences, no extra text:
{{
  "match_score": <integer 0-100>,
  "skills_present": [<list of strings: skills from JD found in resume>],
  "skills_missing": [<list of strings: skills from JD NOT found in resume>],
  "advice": [<list of 3-5 strings: specific actionable improvements>]
}}

Job description:
{jd_text}"""

    with st.spinner("Analyzing your resume..."):
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"

            response = requests.post(url, json={
                "contents": [{
                    "parts": [
                        {"inline_data": {"mime_type": "application/pdf", "data": pdf_base64}},
                        {"text": prompt}
                    ]
                }],
                "generationConfig": {"temperature": 0.1}
            })

            if not response.ok:
                err = response.json()
                st.error(f"API error: {err.get('error', {}).get('message', response.status_code)}")
                st.stop()

            data = response.json()
            raw = data["candidates"][0]["content"]["parts"][0]["text"]
            clean = raw.replace("```json", "").replace("```", "").strip()
            result = json.loads(clean)

        except json.JSONDecodeError as e:
            st.error(f"Could not parse response as JSON: {e}")
            st.stop()
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()

    # --- Results ---
    score = int(result["match_score"])
    present = result["skills_present"]
    missing = result["skills_missing"]
    advice = result["advice"]

    # Score + counts
    m1, m2, m3 = st.columns(3)
    m1.metric("Match score", f"{score}%")
    m2.metric("Skills present", len(present))
    m3.metric("Skills missing", len(missing))

    # Progress bar with label
    st.progress(score / 100)
    if score >= 70:
        st.success("Strong match")
    elif score >= 45:
        st.warning("Partial match — some gaps to address")
    else:
        st.error("Low match — significant gaps to close")

    st.divider()

    # Skills columns
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("**✅ What you have**")
        for skill in present:
            st.success(skill)

    with c2:
        st.markdown("**❌ What's missing**")
        for skill in missing:
            st.error(skill)

    st.divider()

    # Advice
    st.markdown("**💡 What to do next**")
    for tip in advice:
        st.markdown(f"→ {tip}")
