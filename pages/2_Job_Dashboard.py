import json
import streamlit as st
from modules.llm_resume import analyze_job


# Load today's detected jobs
def load_jobs_today():
    try:
        with open("data/jobs_today.json", "r") as f:
            return json.load(f)
    except:
        return []


st.title("📊 Job Dashboard")

jobs_today = load_jobs_today()
jid = 0

st.subheader(f"Jobs Found Today: {len(jobs_today)}")

if len(jobs_today) == 0:
    st.info("No new jobs found yet today.")
else:
    for job in jobs_today:
        with st.expander(f"{job['title']} — {job['company']}"):
            st.write(f"📍 **Location:** {job['location']}")
            st.write(f"🔗 [View Job Posting]({job['link']})")

            if st.button(f"Analyze this job: {job['link']}"):
                result = analyze_job(job)
                st.json(result)
                jid += 1
