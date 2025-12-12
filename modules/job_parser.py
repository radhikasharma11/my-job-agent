import re


def parse_linkedin_job_email(body_text):
    """
    Parse LinkedIn job alert digest emails.
    Extracts job title, company, location, and job link.
    """

    jobs = []

    # Normalize newlines
    lines = body_text.split("\n")
    lines = [l.strip() for l in lines if l.strip()]

    # LinkedIn job links look like:
    # https://www.linkedin.com/comm/jobs/view/<ID>/
    link_pattern = r"https://www\.linkedin\.com/comm/jobs/view/[0-9]+"
    separator_pattern = r"---+"

    current = {"title": None, "company": None, "location": None, "link": None}

    i = 0
    while i < len(lines):
        line = lines[i]

        separator_match = re.search(separator_pattern, line)
        if separator_match:
            i += 1
            continue

        # Detect job link
        link_match = re.search(link_pattern, line)
        if link_match:
            # Complete job entry if we have at least title + link
            if current["title"] and current["company"]:
                current["link"] = link_match.group(0)
                jobs.append(current)

            # Reset for next job
            current = {"title": None, "company": None, "location": None, "link": None}
            i += 1
            continue

        # Detect job title (heuristic: capital letter start, no colon, short text)
        if (
            current["title"] is None
            and len(line.split()) <= 10
            and not line.endswith(":")
            and not line.lower().startswith("view job")
            and not line.lower().startswith("new jobs match")
            and not line.lower().startswith("your job alert")
            and not line.lower().startswith("this company is actively hiring")
        ):
            current["title"] = line
            i += 1
            continue

        # Detect company
        if current["title"] and current["company"] is None:
            current["company"] = line
            i += 1
            continue

        # Detect location
        if current["title"] and current["company"] and current["location"] is None:
            current["location"] = line
            i += 1
            continue

        i += 1

    return jobs
