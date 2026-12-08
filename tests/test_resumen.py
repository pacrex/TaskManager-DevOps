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


def test_resumen_vacio(cliente):
    r = cliente.get("/api/resumen")
    assert r.status_code == 200
    datos = r.get_json()
    assert datos["total"] == 0
    assert datos["por_estado"] == {"pendiente": 0, "en proceso": 0, "terminada": 0}
    assert datos["por_prioridad"] == {"alta": 0, "media": 0, "baja": 0}


def test_resumen_cuenta_por_estado_y_prioridad(cliente):
    crear(cliente, "A", estado="pendiente", prioridad="alta")
    crear(cliente, "B", estado="terminada", prioridad="alta")
    crear(cliente, "C", estado="terminada", prioridad="baja")
    datos = cliente.get("/api/resumen").get_json()
    assert datos["total"] == 3
    assert datos["por_estado"]["terminada"] == 2
    assert datos["por_estado"]["pendiente"] == 1
    assert datos["por_prioridad"]["alta"] == 2
    assert datos["por_prioridad"]["baja"] == 1