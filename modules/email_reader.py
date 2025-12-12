import imapclient
import pyzmail
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL_USER")
PASSWORD = os.getenv("EMAIL_PASS")

IMAP_SERVER = "imap.gmail.com"


def fetch_latest_linkedin_alerts(limit=10):
    """Fetch latest LinkedIn job alert emails and return list of dicts."""

    mail = imapclient.IMAPClient(IMAP_SERVER, ssl=True)
    mail.login(EMAIL, PASSWORD)

    mail.select_folder("INBOX")

    # Search for LinkedIn Job Alert emails only
    messages = mail.search(["FROM", "jobalerts-noreply@linkedin.com"])

    if not messages:
        return []

    # Get the latest N messages
    messages = messages[-limit:]

    job_alerts = []

    for msg_id in messages:
        raw_msg = mail.fetch(msg_id, ["BODY[]"])
        email_message = pyzmail.PyzMessage.factory(raw_msg[msg_id][b"BODY[]"])

        subject = email_message.get_subject()
        body = (
            email_message.text_part.get_payload().decode("utf-8")
            if email_message.text_part
            else ""
        )

        job_alerts.append({"id": msg_id, "subject": subject, "body": body})

    mail.logout()
    return job_alerts
