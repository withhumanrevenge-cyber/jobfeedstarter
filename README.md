# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
See `ISSUE.md` for the task and `NOTES.md` for what was fixed.

## Run

```
pip install -r requirements.txt
pytest -q
uvicorn server:app --reload
```

- Page: http://localhost:8000/ (city filter + search, mobile-first)
- API: `GET /jobs?city=Pune&q=analyst` (add `&fresher_only=false` for all posts), `GET /cities`
- API docs: http://localhost:8000/docs

## Deploy (Render)

Build: `pip install -r requirements.txt` · Start: `uvicorn server:app --host 0.0.0.0 --port $PORT`
