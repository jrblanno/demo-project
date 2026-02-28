"""Tests for demo project."""
import time

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "uptime_seconds" in data
    assert isinstance(data["uptime_seconds"], (int, float))
    assert data["uptime_seconds"] >= 0


def test_health_uptime_increases():
    r1 = client.get("/health").json()
    time.sleep(0.1)
    r2 = client.get("/health").json()
    assert r2["uptime_seconds"] >= r1["uptime_seconds"]


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
