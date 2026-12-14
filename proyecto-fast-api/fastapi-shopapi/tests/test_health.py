# tests/test_health.py
def test_health_check(client):
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0"}


def test_debug_users_sample(client):
    response = client.get("/api/_debug/users-sample/")
    assert response.status_code == 200
    body = response.json()
    assert body["username"] == "usuario_demo"
    assert "hashed_password" not in body


def test_app_startup_creates_tables(monkeypatch):
    from fastapi.testclient import TestClient

    from app.presentation import main

    called = False

    def create_tables_spy():
        nonlocal called
        called = True

    monkeypatch.setattr(main, "create_tables", create_tables_spy)

    with TestClient(main.app):
        pass

    assert called