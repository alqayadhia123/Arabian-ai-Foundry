from fastapi.testclient import TestClient
import app.main as main

client = TestClient(main.app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_readiness_when_database_is_available(monkeypatch):
    monkeypatch.setattr(main, "check_database_connection", lambda: True)
    response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready", "database": "available"}


def test_readiness_when_database_is_unavailable(monkeypatch):
    monkeypatch.setattr(main, "check_database_connection", lambda: False)
    response = client.get("/health/ready")
    assert response.status_code == 503
    assert response.json() == {"status": "not_ready", "database": "unavailable"}


def test_stage_catalog_has_eight_ordered_stages():
    response = client.get("/api/v1/stages")
    assert response.status_code == 200
    payload = response.json()
    assert payload["total"] == 8
    assert [item["order"] for item in payload["items"]] == list(range(1, 9))
    assert all(item["name_ar"] for item in payload["items"])


def test_stage_detail_and_unknown_stage():
    assert client.get("/api/v1/stages/data").status_code == 200
    assert client.get("/api/v1/stages/not-a-stage").status_code == 404
