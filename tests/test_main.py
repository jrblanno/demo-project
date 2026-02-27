"""Tests for demo project."""
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_greet_returns_greeting():
    response = client.get("/greet/Juan")
    assert response.status_code == 200
    assert response.json() == {"greeting": "Hello, Juan! Welcome to the demo project."}


def test_greet_different_names():
    for name in ["Alice", "Bob", "World"]:
        response = client.get(f"/greet/{name}")
        assert response.status_code == 200
        assert response.json() == {"greeting": f"Hello, {name}! Welcome to the demo project."}


def test_goodbye():
    response = client.get("/goodbye")
    assert response.status_code == 200
    assert response.json() == {"message": "Goodbye, see you next time!"}
