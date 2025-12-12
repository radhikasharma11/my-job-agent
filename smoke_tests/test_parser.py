from modules.email_reader import fetch_latest_linkedin_alerts
from modules.job_parser import parse_linkedin_job_email

alerts = fetch_latest_linkedin_alerts(limit=1)

email = alerts[0]
print("Subject:", email["subject"])

jobs = parse_linkedin_job_email(email["body"])
print(jobs)
