from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_events_route():
    response = client.get("/events")
    assert response.status_code == 200
