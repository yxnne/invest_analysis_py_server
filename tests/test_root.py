from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_root():
    res = client.get("/api/v1/")
    assert res.status_code == 200
    assert res.json().get("status") == "ok"

