# NOTES

- **Broke:** `min_years` took the *last* number ("0-2 yrs" → 2, "1-3 years" → 3), so ranged fresher posts were dropped. `normalize_city` looked aliases up case-sensitively ("Bangalore" missed). `dedupe` keyed on raw strings, so case/alias variants ("PUNE"/"pune", "bangalore"/"Bengaluru") stayed as duplicates.
- **Changed:** `min_years` takes the smallest number; `normalize_city` lowercases + collapses whitespace before alias lookup; `dedupe` keys on lowercased company/title + normalized city. 325 raw → 231 unique → 164 fresher.
- **Added:** `search(jobs, city, role_contains, fresher_only)` (newest first) behind FastAPI `GET /jobs?city=&q=&fresher_only=` plus `GET /cities`; a mobile-first page (`web/index.html`, no build step) served at `/` with a city filter and debounced search. Tests in `tests/test_search.py`; original tests untouched.
- **Threw away:** URL-based dedupe (stripping `utm_*`): company+title+city already catches the dupes, and a URL key can merge different jobs. A first stdlib `http.server` version, swapped for FastAPI (validation, `/docs`). A React/Vite frontend: one HTML file is enough.
- **Limits:** `is_fresher` trusts the experience field only, so "Senior Software Engineer / Fresher" passes. "Remote" is treated as a city. No pagination. Data is loaded once at startup.
