from models.embeddings import embed
from vector.faiss_index import search_similar


def match_jobs(resume_text: str, top_k: int = 5):
    """
    Returns top_k most relevant jobs for the given resume text.

    Output format:
    [
        (job_id, similarity_score),
        ...
    ]
    """

    if not resume_text or not resume_text.strip():
        return []

    # 1️⃣ Generate embedding for resume
    resume_vec = embed(resume_text)

    # 2️⃣ Search FAISS index (fetch more, then clean)
    raw_results = search_similar(resume_vec, top_k * 2)

    cleaned = []
    seen = set()

    for job_id, score in raw_results:
        if job_id in seen:
            continue
        seen.add(job_id)

        # Defensive conversion
        try:
            score = float(score)
        except Exception:
            continue

        # Ignore invalid / negative similarity
        if score <= 0:
            continue

        # Normalize & stabilize score
        score = round(score, 4)

        cleaned.append((job_id, score))

        if len(cleaned) >= top_k:
            break

    return cleaned
