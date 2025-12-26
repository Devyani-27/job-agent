import requests
from bs4 import BeautifulSoup
import re
import os

# =========================
# API CONFIG
# =========================
REMOTIVE_API = "https://remotive.com/api/remote-jobs"
JSEARCH_API = "https://jsearch.p.rapidapi.com/search"

JSEARCH_HEADERS = {
    "X-RapidAPI-Key": os.getenv("RAPIDAPI_KEY", ""),  # set env variable
    "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
}

# =========================
# HELPERS
# =========================
def clean_html(html: str) -> str:
    return BeautifulSoup(html, "html.parser").get_text(" ").strip()


def extract_skills(text: str) -> list[str]:
    SKILLS = [
        # Languages
        "python", "java", "c\\+\\+", "c#", "javascript", "typescript",

        # Frontend
        "react", "angular", "vue", "html", "css", "bootstrap",

        # Backend
        "spring boot", "spring", "flask", "django", "node", "express",

        # Databases
        "sql", "mysql", "postgres", "mongodb", "sqlite",

        # Cloud & DevOps
        "aws", "azure", "gcp", "docker", "kubernetes",

        # AI / ML
        "machine learning", "deep learning", "nlp",
        "tensorflow", "pytorch", "scikit-learn",

        # Tools
        "git", "ci/cd", "rest", "api"
    ]

    text = text.lower()
    found = set()

    for skill in SKILLS:
        if re.search(rf"\b{skill}\b", text):
            found.add(skill.replace("\\", ""))

    return sorted(found)


def summarize_description(text: str, max_sentences: int = 2) -> str:
    sentences = re.split(r"[.!?]", text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 30]
    return ". ".join(sentences[:max_sentences])


def is_fresher_friendly(title: str) -> bool:
    SENIOR_KEYWORDS = [
        "senior", "lead", "principal", "architect",
        "staff", "manager", "head"
    ]
    return not any(k in title for k in SENIOR_KEYWORDS)


# =========================
# SOURCE 1: REMOTIVE
# =========================
def fetch_from_remotive(keyword, location, limit):
    jobs = []

    response = requests.get(REMOTIVE_API, timeout=10)
    response.raise_for_status()
    data = response.json()

    for job in data.get("jobs", []):
        title = job.get("title", "").lower()

        if keyword.lower() not in title:
            continue
        if not is_fresher_friendly(title):
            continue

        job_location = job.get("candidate_required_location", "").lower()
        if location and location.lower() not in job_location and "anywhere" not in job_location:
            continue

        desc = clean_html(job.get("description", ""))

        jobs.append({
            "source": "remotive",
            "title": job.get("title"),
            "company": job.get("company_name"),
            "location": job.get("candidate_required_location"),
            "skills": extract_skills(desc),
            "summary": summarize_description(desc),
            "description": desc
        })

        if len(jobs) >= limit:
            break

    return jobs


# =========================
# SOURCE 2: JSEARCH
# =========================
def fetch_from_jsearch(keyword, location, limit):
    jobs = []

    params = {
        "query": f"{keyword} {location}",
        "page": "1",
        "num_pages": "1"
    }

    response = requests.get(
        JSEARCH_API,
        headers=JSEARCH_HEADERS,
        params=params,
        timeout=10
    )
    response.raise_for_status()
    data = response.json()

    for job in data.get("data", []):
        title = job.get("job_title", "").lower()

        if not is_fresher_friendly(title):
            continue

        desc = job.get("job_description", "")

        jobs.append({
            "source": "jsearch",
            "title": job.get("job_title"),
            "company": job.get("employer_name"),
            "location": job.get("job_country"),
            "skills": extract_skills(desc),
            "summary": summarize_description(desc),
            "description": desc
        })

        if len(jobs) >= limit:
            break

    return jobs


# =========================
# MAIN FETCHER (AUTO FALLBACK)
# =========================
def fetch_jobs(keyword="software engineer", location="india", limit=20):
    print("🔍 Fetching jobs (multi-source)...")

    jobs = []

    # Try JSearch first
    try:
        jobs = fetch_from_jsearch(keyword, location, limit)
        if jobs:
            print(f"✅ JSearch jobs fetched: {len(jobs)}")
            return jobs
    except Exception as e:
        print(f"⚠️ JSearch failed: {e}")

    # Fallback to Remotive
    try:
        jobs = fetch_from_remotive(keyword, location, limit)
        print(f"✅ Remotive jobs fetched: {len(jobs)}")
        return jobs
    except Exception as e:
        print(f"❌ Remotive failed: {e}")

    return []
