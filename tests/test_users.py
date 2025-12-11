import os
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from fastapi.testclient import TestClient
from app.main import app


def test_create_and_list_users(tmp_path):
    with TestClient(app) as client:
        payload = {"email": "alice@example.com", "full_name": "Alice"}
        res = client.post("/api/v1/users/", json=payload)
        assert res.status_code == 200
        data = res.json()
        assert data["email"] == payload["email"]

        res_list = client.get("/api/v1/users/?limit=10")
        assert res_list.status_code == 200
        users = res_list.json()
        assert any(u["email"] == payload["email"] for u in users)
