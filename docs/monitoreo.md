# Operación y monitoreo

## Registro de monitoreo (completar con la URL real)

| Fecha/hora | Disponibilidad (`/health`) | Tiempo de respuesta | Errores | Almacenamiento correcto | Funciones principales |
|---|---|---|---|---|---|
| | ☐ 200 OK | ___ ms | ☐ Ninguno | ☐ Sí | ☐ RF01–RF06 |

Comando para medir disponibilidad y tiempo de respuesta:

```bash
curl -s -o /dev/null -w "HTTP %{http_code} - %{time_total}s\n" https://TU-URL/health
```

## Registro de incidencias (GitHub Issues)
Cada incidencia debe incluir: fecha de detección, funcionalidad afectada, descripción, evidencia, responsable y solución aplicada.

Incidencia conocida de ejemplo (real para el plan gratuito de Render): **la aplicación tarda ~50 s en responder tras un periodo de inactividad** (el servicio se suspende). Solución: aceptar el arranque en frío o usar un monitor externo que consulte `/health`.

## Mejoras propuestas para v1.1.0 / v2.0.0
1. Autenticación de usuarios (cada empleado ve y asigna sus tareas).
2. Filtros y búsqueda por estado, prioridad y texto.
3. Base de datos persistente (PostgreSQL) en lugar de SQLite efímero.
4. Responsable y fecha límite en cada tarea.
5. Notificaciones por correo de tareas próximas a vencer.
6. Reporte de productividad (tareas terminadas por semana).
7. Despliegue automático con GitHub Actions tras CI en verde.
