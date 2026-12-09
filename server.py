"""FastAPI app: GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON list, newest first.
Also serves the frontend page at /.
Run: uvicorn server:app --reload   (docs at /docs)"""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from jobfeed.feed import load, search

ROOT = Path(__file__).resolve().parent
JOBS = load(str(ROOT / "data" / "jobs.json"))

app = FastAPI(title="Job feed", description="Fresher job feed: search by city and role.")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])


@app.get("/jobs")
def jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    """Deduped, city-normalized jobs filtered by city and title substring, newest first."""
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/cities")
def cities(fresher_only: bool = True):
    """Distinct normalized cities present in the feed, for the city filter."""
    return sorted({j["city"] for j in search(JOBS, fresher_only=fresher_only)})


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(ROOT / "web" / "index.html")
