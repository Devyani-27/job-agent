from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, List
import asyncio
from bs4 import BeautifulSoup

from agents.scraper import load_jobs
from agents.planner import run_pipeline
from agents.job_fetcher import fetch_jobs
from vector.faiss_index import add_job_embedding
from models.embeddings import embed

app = FastAPI()

# ------------------------
# CORS
# ------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ------------------------
# Request Schema
# ------------------------
class ApplyRequest(BaseModel):
    resume: str
    user_profile: Optional[Dict] = None
    user_id: int = 1


jobs: List[Dict] = []


# ------------------------
# Helpers
# ------------------------
def clean_html(raw_html: str) -> str:
    return BeautifulSoup(raw_html, "html.parser").get_text("\n").strip()


# ------------------------
# Startup: Load & Index Jobs
# ------------------------
@app.on_event("startup")
async def startup():
    global jobs

    try:
        loop = asyncio.get_event_loop()
        jobs = await loop.run_in_executor(None, fetch_jobs)

        if not jobs:
            raise Exception("No jobs fetched from API")

    except Exception as e:
        print(f"⚠️ Fetch failed: {e}")
        print("🔁 Loading static jobs as fallback...")
        jobs = load_jobs()

    # Index embeddings
    for job in jobs:
        add_job_embedding(
            job["id"],
            embed(job["description"])
        )

    print(f"✅ Backend ready | {len(jobs)} jobs indexed")


# ------------------------
# Apply Endpoint
# ------------------------
@app.post("/apply")
def apply(req: ApplyRequest):
    pipeline_results = run_pipeline(
        resume=req.resume,
        jobs=jobs,
        user_id=req.user_id,
        user_profile=req.user_profile
    )

    # Safety: ensure list
    results: List[Dict] = pipeline_results if isinstance(pipeline_results, list) else []

    # Clean cover letters
    for r in results:
        if r.get("cover_letter"):
            r["cover_letter"] = clean_html(r["cover_letter"])

    # ✅ ALWAYS return a stable shape
    return {
        "results": results
    }
