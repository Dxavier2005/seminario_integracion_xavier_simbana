# tests/test_health.py
def test_estado_servicio_sacramentos(client):
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0"}


def test_muestra_usuarios_parroquiales_sin_contrasena(client):
    response = client.get("/api/_debug/users-sample/")
    assert response.status_code == 200
    body = response.json()
    assert body["nombre_usuario"] == "feligres_demo"
    assert "contrasena_hash" not in body