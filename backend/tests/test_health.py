from fastapi.testclient import TestClient
from rugby_analysis.main import app, okReturn

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == okReturn