import json
import os

MEMORY_FILE = "data/jobs_seen.json"
TODAY_JOBS = "data/jobs_today.json"


def load_seen_jobs():
    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_seen_jobs(jobs):
    with open(MEMORY_FILE, "w") as f:
        json.dump(jobs, f, indent=2)


def is_new_job(job, seen_jobs):
    """
    Compares using job link (unique per job).
    """
    for s in seen_jobs:
        if s["link"] == job["link"]:
            return False
    return True


def save_today_jobs(new_jobs):
    open("data/jobs_today.json", "w").close()
    with open("data/jobs_today.json", "w") as f:
        json.dump(new_jobs, f, indent=2)
