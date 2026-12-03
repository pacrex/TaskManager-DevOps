# Historias de usuario

## HU-01: Registrar tareas (RF01)
Como usuario del sistema, quiero registrar nuevas tareas para organizar mis actividades.

**Criterios de aceptación**
- El sistema debe permitir ingresar el nombre de la tarea.
- El sistema debe permitir agregar una descripción.
- El sistema debe permitir seleccionar una prioridad.
- El sistema debe guardar la tarea.
- El sistema debe mostrar un mensaje de confirmación.
- Si el nombre está vacío, el sistema debe mostrar una validación.

## HU-02: Consultar tareas (RF02)
Como usuario, quiero ver todas las tareas registradas para saber qué actividades existen.

**Criterios de aceptación**
- Debe mostrarse el listado completo de tareas.
- Cada tarea debe mostrar nombre, descripción, prioridad y estado.
- Si no hay tareas, debe mostrarse el mensaje "No hay tareas registradas".

## HU-03: Editar tareas (RF03)
Como usuario, quiero modificar la información de una tarea para mantenerla actualizada.

**Criterios de aceptación**
- Debe permitir cargar los datos de una tarea en el formulario.
- Debe permitir modificar nombre, descripción, prioridad y estado.
- El nombre no puede quedar vacío.
- El cambio debe reflejarse en el listado.

## HU-04: Eliminar tareas (RF04)
Como usuario, quiero eliminar tareas para quitar actividades duplicadas o que ya no aplican.

**Criterios de aceptación**
- Debe solicitar confirmación antes de eliminar.
- La tarea debe desaparecer del listado.
- Si la tarea no existe, el sistema debe informar el error.

## HU-05: Cambiar estado de tareas (RF05)
Como usuario, quiero cambiar el estado de una tarea para conocer su progreso.

**Criterios de aceptación**
- Debe permitir seleccionar pendiente.
- Debe permitir seleccionar en proceso.
- Debe permitir seleccionar terminada.
- El cambio debe reflejarse en el listado de tareas.

## HU-06: Asignar prioridad (RF06)
Como usuario, quiero clasificar las tareas como alta, media o baja para atender primero las más importantes.

**Criterios de aceptación**
- Debe permitir seleccionar alta, media o baja.
- La prioridad debe guardarse junto con la tarea.
- La prioridad debe distinguirse visualmente en el listado.

## HU-07: Pruebas automáticas antes de publicar (DevOps)
Como equipo de desarrollo, queremos que las pruebas se ejecuten automáticamente en cada cambio para evitar publicar errores.

**Criterios de aceptación**
- GitHub Actions ejecuta pytest en cada push y Pull Request a `main`.
- Un cambio con pruebas fallidas es visible en la pestaña Actions.

## HU-08: Supervisar el sistema publicado (DevOps)
Como equipo de operación, queremos verificar la disponibilidad del sistema para detectar fallas rápidamente.

**Criterios de aceptación**
- Existe un endpoint `/health` que informa el estado y la base de datos.
- Los incidentes se registran en GitHub Issues.
