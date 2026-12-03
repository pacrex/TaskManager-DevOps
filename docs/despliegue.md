# Despliegue en Render

1. Crear cuenta en https://render.com e iniciar sesión con GitHub.
2. **New → Blueprint** (usa `render.yaml`) o **New → Web Service** y seleccionar `TaskManager-DevOps`.
3. Si es Web Service manual:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment variables:** `PYTHON_VERSION=3.12.7`, `DATABASE=/tmp/tareas.db`
   - **Health Check Path:** `/health`
4. Presionar **Deploy** y esperar a que el estado sea *Live*.
5. Copiar la URL pública (`https://taskmanager-devops.onrender.com` o similar).

> Nota: en el plan gratuito el disco es efímero, por lo que SQLite se reinicia en cada redeploy o reposo. Se registra como mejora (migrar a PostgreSQL o disco persistente).

## Verificación
- [ ] La URL carga la página principal.
- [ ] `URL/health` responde `{"estado":"ok",...}`.
- [ ] Se puede registrar, editar, eliminar una tarea y cambiar su estado.
