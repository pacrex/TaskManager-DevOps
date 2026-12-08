import pytest

from app import create_app


@pytest.fixture
def cliente(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True
    return app.test_client()


def test_nombre_nulo_es_rechazado(cliente):
    r = cliente.post("/api/tareas", json={"nombre": None})
    assert r.status_code == 400
    assert cliente.get("/api/tareas").get_json() == []