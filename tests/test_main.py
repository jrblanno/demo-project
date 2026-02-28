"""Tests for demo project."""
import sys

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    data = response.json()
    assert data["api_version"] == "2.0.0"
    assert data["python_version"] == sys.version.split()[0]
    assert data["framework"] == "fastapi"


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
