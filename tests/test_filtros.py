import pytest

from app import create_app


@pytest.fixture
def cliente(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True
    return app.test_client()


def crear(cliente, nombre, estado="pendiente", prioridad="media"):
    r = cliente.post("/api/tareas", json={"nombre": nombre, "estado": estado, "prioridad": prioridad})
    assert r.status_code == 201


def test_filtrar_por_estado(cliente):
    crear(cliente, "A", estado="pendiente")
    crear(cliente, "B", estado="terminada")
    r = cliente.get("/api/tareas?estado=terminada")
    assert r.status_code == 200
    assert [t["nombre"] for t in r.get_json()] == ["B"]


def test_filtrar_por_prioridad(cliente):
    crear(cliente, "A", prioridad="alta")
    crear(cliente, "B", prioridad="baja")
    r = cliente.get("/api/tareas?prioridad=alta")
    assert [t["nombre"] for t in r.get_json()] == ["A"]


def test_sin_filtros_devuelve_todas(cliente):
    crear(cliente, "A")
    crear(cliente, "B")
    assert len(cliente.get("/api/tareas").get_json()) == 2


def test_filtro_invalido_devuelve_error(cliente):
    assert cliente.get("/api/tareas?estado=inexistente").status_code == 400
    assert cliente.get("/api/tareas?prioridad=urgente").status_code == 400