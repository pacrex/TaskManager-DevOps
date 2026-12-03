import pytest

from app import create_app, validar_tarea


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True
    return app.test_client()


def crear(client, **kw):
    datos = {"nombre": "Realizar actividad DevOps", **kw}
    return client.post("/api/tareas", json=datos)


# --- Validación (unitarias) ---
def test_validar_nombre_obligatorio():
    _, error = validar_tarea({"nombre": "   "})
    assert error


def test_validar_estado_invalido():
    _, error = validar_tarea({"nombre": "x", "estado": "xyz"})
    assert "Estado" in error


def test_validar_prioridad_invalida():
    _, error = validar_tarea({"nombre": "x", "prioridad": "urgente"})
    assert "Prioridad" in error


def test_validar_nombre_largo():
    _, error = validar_tarea({"nombre": "a" * 101})
    assert error


# --- CP01 / RF01 ---
def test_registro_tarea(client):
    r = crear(client, descripcion="Descripción", prioridad="alta")
    assert r.status_code == 201
    t = r.get_json()
    assert t["nombre"] == "Realizar actividad DevOps"
    assert t["estado"] == "pendiente"
    assert t["prioridad"] == "alta"


# --- CP02 ---
def test_registro_sin_nombre(client):
    r = client.post("/api/tareas", json={"nombre": ""})
    assert r.status_code == 400
    assert "obligatorio" in r.get_json()["error"]


def test_registro_sin_json(client):
    assert client.post("/api/tareas", data="x").status_code == 400


# --- CP03 / RF02 ---
def test_consultar_tareas(client):
    assert client.get("/api/tareas").get_json() == []
    crear(client)
    crear(client, nombre="Otra")
    assert len(client.get("/api/tareas").get_json()) == 2


# --- CP04 / RF03 ---
def test_editar_tarea(client):
    tid = crear(client).get_json()["id"]
    r = client.put(f"/api/tareas/{tid}", json={"nombre": "Nuevo nombre", "descripcion": "d"})
    assert r.status_code == 200
    assert r.get_json()["nombre"] == "Nuevo nombre"


def test_editar_inexistente(client):
    assert client.put("/api/tareas/999", json={"nombre": "x"}).status_code == 404


def test_editar_nombre_vacio(client):
    tid = crear(client).get_json()["id"]
    assert client.put(f"/api/tareas/{tid}", json={"nombre": ""}).status_code == 400


# --- CP05 / RF04 ---
def test_eliminar_tarea(client):
    tid = crear(client).get_json()["id"]
    assert client.delete(f"/api/tareas/{tid}").status_code == 200
    assert client.get("/api/tareas").get_json() == []


def test_eliminar_inexistente(client):
    assert client.delete("/api/tareas/999").status_code == 404


# --- CP06 / RF05 ---
@pytest.mark.parametrize("estado", ["pendiente", "en proceso", "terminada"])
def test_cambiar_estado(client, estado):
    tid = crear(client).get_json()["id"]
    r = client.put(f"/api/tareas/{tid}", json={"estado": estado})
    assert r.get_json()["estado"] == estado


def test_estado_invalido(client):
    tid = crear(client).get_json()["id"]
    assert client.put(f"/api/tareas/{tid}", json={"estado": "nada"}).status_code == 400


# --- CP07 / RF06 ---
@pytest.mark.parametrize("prioridad", ["alta", "media", "baja"])
def test_prioridad(client, prioridad):
    r = crear(client, prioridad=prioridad)
    assert r.get_json()["prioridad"] == prioridad


# --- Interfaz y monitoreo ---
def test_pagina_principal(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"TaskManager" in r.data


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["estado"] == "ok"
