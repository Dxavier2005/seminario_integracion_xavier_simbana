# tests/conftest.py
import pytest
from fastapi.testclient import TestClient

from app.presentation.main import app


@pytest.fixture()
def client() -> TestClient:
    """Cliente HTTP de prueba para los endpoints de cursos sacramentales,
    inscripciones y usuarios parroquiales.
    """
    return TestClient(app)