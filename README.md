# TaskManager-DevOps

Sistema web para la gestión de tareas (caso TechSolutions). Flask + SQLite + GitHub Actions.

## Funcionalidades

| Código | Funcionalidad |
|---|---|
| RF01 | Registrar tareas |
| RF02 | Consultar tareas |
| RF03 | Editar tareas |
| RF04 | Eliminar tareas |
| RF05 | Cambiar estado (pendiente / en proceso / terminada) |
| RF06 | Asignar prioridad (alta / media / baja) |

## Ejecutar localmente

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py          # http://127.0.0.1:5000
pytest                 # ejecutar pruebas
```

## API

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/tareas` | Listar tareas |
| POST | `/api/tareas` | Crear tarea (`nombre` obligatorio) |
| PUT | `/api/tareas/<id>` | Editar tarea / cambiar estado / prioridad |
| DELETE | `/api/tareas/<id>` | Eliminar tarea |
| GET | `/health` | Estado del servicio (monitoreo) |

## Flujo DevOps

- **Plan:** GitHub Projects + Issues (`docs/historias_usuario.md`, `docs/issues.md`)
- **Code:** ramas `feature/*` + Pull Requests hacia `main`
- **CI:** `.github/workflows/ci.yml` ejecuta pytest en cada push/PR
- **Test:** `docs/matriz_pruebas.md`
- **Release:** `.github/workflows/cd.yml` genera el artefacto al publicar un Release
- **Deploy:** Render (`render.yaml`), ver `docs/despliegue.md`
- **Operate/Monitor:** `/health` + Issues (`docs/monitoreo.md`)

## Documentación

Ver carpeta `docs/` y `docs/resultados.md` (documento de resultados y conclusiones).

## Flujo de trabajo individual

Al ser un proyecto de una sola persona: un issue por tarea asignado a uno mismo, una rama `feature/*` por funcionalidad, y un Pull Request por rama hacia `main`. GitHub no permite aprobar el propio PR, así que se revisa con el checklist de la descripción, se espera el CI en verde y se hace merge.
