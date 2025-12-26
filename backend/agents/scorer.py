import re
from agents.skill_taxonomy import TECHNICAL_SKILLS, SOFT_SKILLS


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower())


def keyword_score(text: str, keywords: list[str]) -> float:
    if not text or not keywords:
        return 0.0

    text = normalize(text)
    hits = 0

    for kw in set(keywords):
        if re.search(rf"\b{re.escape(kw.lower())}\b", text):
            hits += 1

    return hits / max(len(set(keywords)), 1)


def get_relevant_technical_skills(job_title: str) -> list[str]:
    title = job_title.lower()
    collected = []

    for role, skills in TECHNICAL_SKILLS.items():
        if role.replace("_", " ") in title:
            collected.extend(skills)

    if not collected:
        for skills in TECHNICAL_SKILLS.values():
            collected.extend(skills)

    return list(set(collected))


def semantic_overlap_score(resume: str, jd: str) -> float:
    resume_tokens = set(normalize(resume).split())
    jd_tokens = set(normalize(jd).split())

    if not jd_tokens:
        return 0.0

    return len(resume_tokens & jd_tokens) / len(jd_tokens)


def score_resume_job(
    resume: str,
    job_description: str,
    job_title: str = "",
    job_skills: list[str] | None = None
) -> float:

    resume = normalize(resume)
    jd = normalize(job_description)
    title = normalize(job_title)

    tech_keywords = job_skills or get_relevant_technical_skills(job_title)

    tech_score = keyword_score(resume, tech_keywords)
    soft_score = keyword_score(resume, SOFT_SKILLS)
    semantic_score = semantic_overlap_score(resume, jd)

    role_bonus = 0.1 if any(w in resume for w in title.split()) else 0.0

    final_score = (
        0.40 * semantic_score +
        0.40 * tech_score +
        0.20 * soft_score +
        role_bonus
    )

    return round(min(final_score, 1.0) * 100, 1)
