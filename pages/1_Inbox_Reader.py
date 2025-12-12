import streamlit as st
from modules.daily_agent import run_daily_job_agent

st.title("📨 Inbox Reader")

# Create session state for emails if it doesn't exist
if "emails" not in st.session_state:
    st.session_state.emails = []

# Button to fetch emails
if st.button("Fetch Emails"):
    with st.spinner("📥 Fetching your job alerts from Gmail..."):
        emails = run_daily_job_agent()
        st.session_state.emails = emails
    st.success(f"Fetched {len(emails)} emails")

# Display stored emails
for email in st.session_state.emails:
    st.write(
        f"**Location:** {email['location']} **Title:** {email['title']} **Company:** {email['company']} **Link:** {email['link']}"
    )
