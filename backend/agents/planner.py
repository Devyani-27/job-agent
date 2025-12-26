from agents.matcher import match_jobs
from agents.scorer import score_resume_job
from agents.writer import generate_cover_letter
from agents.tracker import save_application


def run_pipeline(resume, jobs, user_id, user_profile=None):
    matched = match_jobs(resume)
    results = []
    seen = set()

    for job_id, similarity in matched:
        if job_id in seen:
            continue
        seen.add(job_id)

        job = next((j for j in jobs if j["id"] == job_id), None)
        if not job:
            continue

        score = score_resume_job(
            resume=resume,
            job_description=job.get("description", ""),
            job_title=job.get("title", ""),
            job_skills=job.get("skills", [])
        )

        cover = generate_cover_letter(
            job_title=job.get("title", ""),
            job_skills=job.get("skills", []),
            job_summary=job.get("summary", ""),
            user_profile=user_profile
        )

        save_application(
            user_id=user_id,
            job_id=job_id,
            score=score,
            cover_letter=cover
        )

        results.append({
            "job_title": job.get("title", ""),
            "similarity": round(similarity, 3),
            "score": score,
            "cover_letter": cover
        })

    return sorted(results, key=lambda x: x["score"], reverse=True)
