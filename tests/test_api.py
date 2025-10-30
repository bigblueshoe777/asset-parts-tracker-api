from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_asset_crud():
    new = {"name":"scope","vendor":"Acme"}
    r = client.post("/assets", json=new)
    assert r.status_code == 201
    asset = r.json()
    rid = asset["id"]

    r = client.get("/assets")
    assert r.status_code == 200
    assert any(a["id"] == rid for a in r.json())

    r = client.get(f"/assets/{rid}")
    assert r.status_code == 200

    r = client.delete(f"/assets/{rid}")
    assert r.status_code == 204
