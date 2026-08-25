from app.main import application
from fastapi.testclient import TestClient


def test_health_endpoint() -> None:
    response = TestClient(application).get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "0.1.0"}


def test_chat_endpoint_is_deterministic() -> None:
    response = TestClient(application).post("/chat/send", json={"message": "hello", "model": "local"})

    assert response.status_code == 200
    assert response.json() == {"response": "olleh", "model": "local"}


def test_memory_round_trip() -> None:
    client = TestClient(application)
    remembered = client.post("/memory/remember", params={"key": "project", "value": "RAA"})

    assert remembered.status_code == 200
    recalled = client.get("/memory/recall/project")
    assert recalled.status_code == 200
    assert recalled.json()["value"] == "RAA"
