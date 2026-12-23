import httpx
from fastapi.testclient import TestClient

from app.api import chat as chat_module
from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat_returns_model_reply(monkeypatch) -> None:
    async def fake_generate_reply(messages):
        assert messages[-1].content == "Hello"
        return "Hello. How can I help?"

    monkeypatch.setattr(chat_module, "generate_reply", fake_generate_reply)
    response = client.post("/api/chat", json={
        "messages": [{"role": "user", "content": "Hello"}]
    })
    assert response.status_code == 200
    assert response.json() == {"reply": "Hello. How can I help?"}


def test_chat_rejects_invalid_conversation() -> None:
    response = client.post("/api/chat", json={
        "messages": [{"role": "assistant", "content": "I speak first"}]
    })
    assert response.status_code == 422


def test_chat_reports_provider_timeout(monkeypatch) -> None:
    from openai import APITimeoutError

    async def fake_generate_reply(messages):
        raise APITimeoutError(request=httpx.Request("POST", "https://api.example.test"))

    monkeypatch.setattr(chat_module, "generate_reply", fake_generate_reply)
    response = client.post("/api/chat", json={
        "messages": [{"role": "user", "content": "Hello"}]
    })
    assert response.status_code == 504
