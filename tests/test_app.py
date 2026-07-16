from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_version_shape():
    r = client.get("/health/version")
    assert r.status_code == 200
    body = r.json()
    assert "git_sha" in body and "env" in body


def test_admin_renders():
    r = client.get("/admin")
    assert r.status_code == 200
    assert "badge" in r.text
