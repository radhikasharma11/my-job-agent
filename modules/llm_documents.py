from groq import Groq

client = Groq()


def generate_tailored_resume(job, base_resume):
    prompt = f"""
You are an expert ATS resume generator.
Using the job description below and the base resume,
rewrite the resume to match the job's skills using professional, concise language.

Job:
{job}

Base Resume:
{base_resume}

Return only the final improved resume (text only, no markdown).
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=2048,
    )

    return response.choices[0].message.content


def generate_cover_letter(job, summary):
    prompt = f"""
Write a concise and professional cover letter for the job below.

Use the candidate summary as the base.

Job:
{job}

Candidate Summary:
{summary}

Return only the final cover letter text.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
    )

    return response.choices[0].message.content
