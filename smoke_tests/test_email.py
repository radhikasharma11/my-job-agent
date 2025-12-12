from modules.email_reader import fetch_latest_linkedin_alerts

alerts = fetch_latest_linkedin_alerts(limit=5)

print(f"Fetched {len(alerts)} job alert emails")

for a in alerts:
    print("---")
    print("Subject:", a["subject"])
    print("Body snippet:", a["body"][:200])
