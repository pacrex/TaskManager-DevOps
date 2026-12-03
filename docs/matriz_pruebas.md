# Matriz de casos de prueba

Pruebas automáticas: `pytest` (22 pruebas, todas aprobadas en la ejecución local). La columna **Resultado obtenido** debe confirmarse por el equipo en la prueba manual sobre la aplicación publicada y adjuntar captura.

| ID | Prueba | Resultado esperado | Prueba automática | Resultado manual |
|---|---|---|---|---|
| CP01 | Registrar una tarea | La tarea se guarda correctamente. | `test_registro_tarea` | ☐ Aprobado |
| CP02 | Registrar una tarea sin nombre | El sistema muestra una validación. | `test_registro_sin_nombre` | ☐ Aprobado |
| CP03 | Consultar tareas | Se muestra el listado. | `test_consultar_tareas` | ☐ Aprobado |
| CP04 | Editar una tarea | Se actualiza la información. | `test_editar_tarea` | ☐ Aprobado |
| CP05 | Eliminar una tarea | La tarea desaparece del listado. | `test_eliminar_tarea` | ☐ Aprobado |
| CP06 | Cambiar estado | Se actualiza el estado. | `test_cambiar_estado` | ☐ Aprobado |
| CP07 | Seleccionar prioridad | Se guarda la prioridad elegida. | `test_prioridad` | ☐ Aprobado |

## Procedimiento manual de ejemplo (CP01)
1. Abrir el sistema.
2. Escribir el nombre "Elaborar documentación".
3. Agregar una descripción y seleccionar prioridad Alta.
4. Presionar **Guardar tarea**.
5. Verificar mensaje de confirmación y que aparezca en el listado.

## Plantilla de reporte de error (GitHub Issue)
- **Título:** (resumen del error)
- **Funcionalidad afectada:**
- **Pasos para reproducir:**
- **Resultado obtenido:**
- **Resultado esperado:**
- **Prioridad:**

Corrección: rama `fix/<descripcion>` → Pull Request → CI en verde → merge.
