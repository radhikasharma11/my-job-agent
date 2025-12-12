from groq import Groq
import json
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY") or input("Enter your Groq API key: ")
client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """
You are a job analysis assistant.
Your task is to analyze job listings and extract structured, ATS-friendly insights.
Keep output short, precise, and machine-readable.

Make sure the JSON is valid.
"""


def analyze_job(job):
    """
    job = {title, company, location, link}
    Returns structured AI analysis.
    """
    user_prompt = f"""
Analyze this job listing and give a structured JSON response.

JOB INFO:
Title: {job["title"]}
Company: {job["company"]}
Location: {job["location"]}
Link: {job["link"]}

Return STRICT JSON with:
- responsibilities: list
- required_skills: list
- nice_to_have: list
- seniority: string (junior/mid/senior/lead)
- summary: short ATS-friendly paragraph
- tags: list of keywords
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=600,
        temperature=0.1,
    )

    text = response.choices[0].message.content
    print("-" * 150)
    print(text)
    print("$" * 150)

    # Groq sometimes returns extra whitespace — safe eval
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"error": "LLM returned invalid JSON", "raw": text}
