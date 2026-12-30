from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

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


def test_chat_empty_message():
    response = client.post(
        "/v1/chat/completions",
        json={"message": ""}
    )

    assert response.status_code == 422

    assert response.json()["error"]["code"] == "INVALID_REQUEST"


def test_chat_missing_message():
    response = client.post(
        "/v1/chat/completions",
        json={}
    )

    assert response.status_code == 422

    assert response.json()["error"]["code"] == "INVALID_REQUEST"


def test_chat_unknown_field():
    response = client.post(
        "/v1/chat/completions",
        json={
            "message": "Hello AI",
            "unexpected_field": "invalid"
        }
    )

    assert response.status_code == 422

    assert response.json()["error"]["code"] == "INVALID_REQUEST"


def test_chat_default_model():
    response = client.post(
        "/v1/chat/completions",
        json={"message": "Hello AI"}
    )

    assert response.status_code == 200

    assert response.json()["model"] == "demo-model"


def test_not_found_error():
    response = client.get("/nonexistent")

    assert response.status_code == 404

    assert response.json() == {
        "error": {
            "code": "HTTP_ERROR",
            "message": "Not Found"
        }
    }

def test_not_found_error():
    response = client.get("/nonexistent")

    assert response.status_code == 404
    assert response.json() == {
        "error": {
            "code": "HTTP_ERROR",
            "message": "Not Found"
        }
    }


def test_internal_server_error():
    with patch(
        "app.api.routes.chat.create_chat_completion",
        side_effect=RuntimeError("Simulated model service failure")
    ):
        test_client = TestClient(app, raise_server_exceptions=False)

        response = test_client.post(
            "/v1/chat/completions",
            json={
                "message": "Hello AI",
                "model": "demo-model"
            }
        )

    assert response.status_code == 500
    assert response.json() == {
        "error": {
            "code": "INTERNAL_SERVER_ERROR",
            "message": "An unexpected error occurred"
        }
    }