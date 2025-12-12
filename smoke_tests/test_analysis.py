from modules.llm_resume import analyze_job

job = {
    "title": "QA Automation Engineer",
    "company": "Siemens",
    "location": "Munich",
    "link": "https://www.linkedin.com/jobs/view/12345",
}

print(analyze_job(job))
