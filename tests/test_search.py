from fastapi.testclient import TestClient
from jobfeed.feed import load, search, fresher_feed
from server import app

client = TestClient(app)

JOBS = load("data/jobs.json")

def test_search_default_matches_fresher_feed():
    assert len(search(JOBS)) == len(fresher_feed(JOBS))

def test_search_sorted_newest_first():
    d = [j["posted_on"] for j in search(JOBS)]
    assert d == sorted(d, reverse=True)

def test_search_city_alias_and_case():
    a = search(JOBS, city="bangalore")
    assert a and all(j["city"] == "Bengaluru" for j in a)
    assert a == search(JOBS, city="BENGALURU")

def test_search_role_contains_case_insensitive():
    r = search(JOBS, role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() for j in r)

def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_no_duplicates_in_results():
    r = search(JOBS, fresher_only=False)
    keys = {(j["company"].lower(), j["title"].lower(), j["city"]) for j in r}
    assert len(keys) == len(r)

def test_jobs_endpoint():
    r = client.get("/jobs", params={"city": "pune", "q": "analyst"})
    assert r.status_code == 200
    data = r.json()
    assert data and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in data)
    assert data == search(JOBS, city="Pune", role_contains="analyst")

def test_jobs_endpoint_fresher_only_false():
    assert len(client.get("/jobs?fresher_only=false").json()) > len(client.get("/jobs").json())

def test_cities_and_page():
    c = client.get("/cities").json()
    assert "Bengaluru" in c and "bangalore" not in c and c == sorted(c)
    assert client.get("/").status_code == 200
