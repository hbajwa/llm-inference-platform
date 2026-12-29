from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_chat_completion():
    response = client.post(
        "/v1/chat/completions",
        json={
            "message": "Hello AI",
            "model": "demo-model"
        }
    )

    assert response.status_code == 200

    assert response.json() == {
        "model": "demo-model",
        "input": "Hello AI",
        "response": "Echo: Hello AI",
        "status": "success"
    }