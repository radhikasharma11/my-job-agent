from modules.email_reader import fetch_latest_linkedin_alerts
from modules.job_parser import parse_linkedin_job_email
from modules.job_memory import (
    load_seen_jobs,
    save_seen_jobs,
    is_new_job,
    save_today_jobs,
)
from modules.llm_resume import analyze_job


def run_daily_job_agent():
    seen = load_seen_jobs()
    new_jobs = []

    alerts = fetch_latest_linkedin_alerts(limit=10)

    for alert in alerts:
        parsed = parse_linkedin_job_email(alert["body"])

        for job in parsed:
            if is_new_job(job, seen):
                print("AI analyzing:", job["title"])
                analysis = analyze_job(job)
                job["analysis"] = analysis

                new_jobs.append(job)
                seen.append(job)

    save_seen_jobs(seen)
    save_today_jobs(new_jobs)

    return new_jobs
