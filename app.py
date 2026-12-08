"""TaskManager - Sistema web para la gestión de tareas (Flask + SQLite)."""
import os
import sqlite3
import time

from flask import Flask, g, jsonify, render_template, request

ESTADOS = ("pendiente", "en proceso", "terminada")
PRIORIDADES = ("alta", "media", "baja")

SCHEMA = """
CREATE TABLE IF NOT EXISTS tareas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT NOT NULL DEFAULT '',
    estado TEXT NOT NULL DEFAULT 'pendiente',
    prioridad TEXT NOT NULL DEFAULT 'media'
);
"""


def validar_tarea(datos, parcial=False):
    """Valida los datos de una tarea. Devuelve (datos_limpios, error)."""
    if not isinstance(datos, dict):
        return None, "El cuerpo de la solicitud debe ser JSON."
    limpio = {}
    if "nombre" in datos or not parcial:
        nombre = datos.get("nombre")
        nombre = "" if nombre is None else str(nombre).strip()
        if not nombre:
            return None, "El nombre de la tarea es obligatorio."
        if len(nombre) > 100:
            return None, "El nombre no puede exceder 100 caracteres."
        limpio["nombre"] = nombre
    if "descripcion" in datos:
        limpio["descripcion"] = str(datos["descripcion"] or "").strip()
    if "estado" in datos:
        estado = str(datos["estado"]).strip().lower()
        if estado not in ESTADOS:
            return None, f"Estado inválido. Use: {', '.join(ESTADOS)}."
        limpio["estado"] = estado
    if "prioridad" in datos:
        prioridad = str(datos["prioridad"]).strip().lower()
        if prioridad not in PRIORIDADES:
            return None, f"Prioridad inválida. Use: {', '.join(PRIORIDADES)}."
        limpio["prioridad"] = prioridad
    return limpio, None


def create_app(db_path=None):
    app = Flask(__name__)
    app.config["DATABASE"] = db_path or os.environ.get("DATABASE", "tareas.db")
    app.config["INICIO"] = time.time()

    def get_db():
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DATABASE"])
            g.db.row_factory = sqlite3.Row
        return g.db

    @app.teardown_appcontext
    def cerrar_db(_exc):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    with app.app_context():
        get_db().executescript(SCHEMA)
        get_db().commit()

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.get("/api/tareas")
    def listar():
        condiciones, valores = [], []
        estado = request.args.get("estado")
        if estado:
            if estado.strip().lower() not in ESTADOS:
                return jsonify({"error": f"Estado inválido. Use: {', '.join(ESTADOS)}."}), 400
            condiciones.append("estado = ?")
            valores.append(estado.strip().lower())
        prioridad = request.args.get("prioridad")
        if prioridad:
            if prioridad.strip().lower() not in PRIORIDADES:
                return jsonify({"error": f"Prioridad inválida. Use: {', '.join(PRIORIDADES)}."}), 400
            condiciones.append("prioridad = ?")
            valores.append(prioridad.strip().lower())
        consulta = "SELECT * FROM tareas"
        if condiciones:
            consulta += " WHERE " + " AND ".join(condiciones)
        filas = get_db().execute(consulta + " ORDER BY id", valores).fetchall()
        return jsonify([dict(f) for f in filas])

        # RF07 - Resumen de tareas por estado y prioridad
    @app.get("/api/resumen")
    def resumen():
        db = get_db()
        total = db.execute("SELECT COUNT(*) FROM tareas").fetchone()[0]
        por_estado = {e: 0 for e in ESTADOS}
        for f in db.execute("SELECT estado, COUNT(*) AS n FROM tareas GROUP BY estado"):
            por_estado[f["estado"]] = f["n"]
        por_prioridad = {p: 0 for p in PRIORIDADES}
        for f in db.execute("SELECT prioridad, COUNT(*) AS n FROM tareas GROUP BY prioridad"):
            por_prioridad[f["prioridad"]] = f["n"]
        return jsonify({"total": total, "por_estado": por_estado, "por_prioridad": por_prioridad})

    # RF01 + RF06 - Registrar tarea con prioridad
    @app.post("/api/tareas")
    def crear():
        datos, error = validar_tarea(request.get_json(silent=True))
        if error:
            return jsonify({"error": error}), 400
        db = get_db()
        cur = db.execute(
            "INSERT INTO tareas (nombre, descripcion, estado, prioridad) "
            "VALUES (?, ?, ?, ?)",
            (
                datos["nombre"],
                datos.get("descripcion", ""),
                datos.get("estado", "pendiente"),
                datos.get("prioridad", "media"),
            ),
        )
        db.commit()
        fila = db.execute("SELECT * FROM tareas WHERE id = ?", (cur.lastrowid,)).fetchone()
        return jsonify(dict(fila)), 201

    # RF03 + RF05 + RF06 - Editar tarea / cambiar estado / prioridad
    @app.put("/api/tareas/<int:tarea_id>")
    def editar(tarea_id):
        datos, error = validar_tarea(request.get_json(silent=True), parcial=True)
        if error:
            return jsonify({"error": error}), 400
        db = get_db()
        if db.execute("SELECT 1 FROM tareas WHERE id = ?", (tarea_id,)).fetchone() is None:
            return jsonify({"error": "Tarea no encontrada."}), 404
        if datos:
            campos = ", ".join(f"{c} = ?" for c in datos)
            db.execute(f"UPDATE tareas SET {campos} WHERE id = ?", (*datos.values(), tarea_id))
            db.commit()
        fila = db.execute("SELECT * FROM tareas WHERE id = ?", (tarea_id,)).fetchone()
        return jsonify(dict(fila))

    # RF04 - Eliminar tarea
    @app.delete("/api/tareas/<int:tarea_id>")
    def eliminar(tarea_id):
        db = get_db()
        cur = db.execute("DELETE FROM tareas WHERE id = ?", (tarea_id,))
        db.commit()
        if cur.rowcount == 0:
            return jsonify({"error": "Tarea no encontrada."}), 404
        return jsonify({"mensaje": "Tarea eliminada."})

    # Operación y monitoreo
    @app.get("/health")
    def health():
        try:
            total = get_db().execute("SELECT COUNT(*) FROM tareas").fetchone()[0]
            bd = "ok"
        except sqlite3.Error:
            total, bd = None, "error"
        codigo = 200 if bd == "ok" else 503
        return jsonify(
            {
                "estado": "ok" if bd == "ok" else "degradado",
                "base_de_datos": bd,
                "tareas": total,
                "uptime_segundos": round(time.time() - app.config["INICIO"], 1),
            }
        ), codigo

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
