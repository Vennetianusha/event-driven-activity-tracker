import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from src.server import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_activity():
    payload = {
        "userId": "123",
        "eventType": "login",
        "timestamp": "2024-01-01T10:00:00Z",
        "payload": {
            "ipAddress": "127.0.0.1"
        }
    }

    response = client.post("/api/v1/activities", json=payload)

    assert response.status_code in [200, 202]