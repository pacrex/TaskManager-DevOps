# Documento de resultados y conclusiones — TaskManager-DevOps

**Integrante:** _(tu nombre)_ — proyecto individual, asumiendo los roles de Product Owner, Desarrollador e Ingeniero DevOps/QA  
**Repositorio:** _(URL)_  **Aplicación publicada:** _(URL)_  **Release:** v1.0.0

## 1. Resumen
Se desarrolló TaskManager, una aplicación web (Flask + SQLite) que cubre los seis requerimientos funcionales (RF01–RF06) para TechSolutions, aplicando las fases DevOps con GitHub: planificación con Projects e Issues, desarrollo con ramas y Pull Requests, integración continua con GitHub Actions y pytest, pruebas funcionales, entrega con Releases, despliegue en Render y monitoreo con `/health` e Issues.

## 2. Resultados por fase

| Fase | Resultado | Evidencia |
|---|---|---|
| Plan | Repo, tablero Board (Backlog, To Do, In Progress, Review, Done), 8 historias de usuario, 19 issues con responsable, prioridad, estimación, fase y fecha | `docs/historias_usuario.md`, `docs/issues.md`, capturas del tablero |
| Code | 100 % de RF01–RF06; trabajo en ramas `feature/*` integradas mediante Pull Requests (autorrevisión con checklist, al ser proyecto individual) | Historial de commits, PRs |
| CI | `ci.yml` ejecuta 22 pruebas en cada push/PR | Pestaña Actions |
| Test | Matriz CP01–CP07 ejecutada manual y automáticamente | `docs/matriz_pruebas.md` |
| Release | v1.0.0 y workflow `cd.yml` que genera el artefacto `TaskManager-v1` | Releases, Actions |
| Deploy | Aplicación publicada en Render | `docs/despliegue.md`, URL pública |
| Operate/Monitor | Revisión de `/health`, incidencias en Issues, 7 mejoras propuestas | `docs/monitoreo.md` |

## 3. Errores detectados y corregidos
_(Completar con los reales de su equipo: Issue #, descripción, PR de corrección y nueva ejecución verde de Actions.)_

## 4. Conclusiones
DevOps redujo los problemas del caso original: la información está centralizada, las tareas tienen estado y prioridad visibles, y las pruebas automáticas evitan publicar versiones con errores. Automatizar CI y entrega disminuyó el trabajo manual y dio retroalimentación inmediata en cada cambio. Como limitación, SQLite en el plan gratuito de Render no es persistente, por lo que la siguiente versión debe migrar a una base de datos administrada.

## 5. Preguntas de análisis

**1. ¿Qué ventajas ofrece utilizar GitHub Projects para organizar un proyecto de software?**  
Centraliza la planificación junto al código: los Issues se vinculan a ramas y Pull Requests, el tablero muestra en tiempo real quién hace qué y en qué estado está, y los campos personalizados (prioridad, estimación, fecha, fase) permiten filtrar y priorizar sin herramientas externas.

**2. ¿Cuál es la diferencia entre Git y GitHub?**  
Git es el sistema de control de versiones distribuido que corre localmente y registra el historial de cambios. GitHub es una plataforma en la nube que aloja repositorios Git y agrega colaboración: Pull Requests, Issues, Projects, Actions y Releases.

**3. ¿Por qué es importante utilizar ramas durante el desarrollo?**  
Permiten que cada integrante trabaje una funcionalidad de forma aislada sin romper `main`, facilitan la revisión del código antes de integrarlo y permiten descartar o revertir cambios fácilmente.

**4. ¿Qué función cumple un Pull Request?**  
Es la solicitud para integrar una rama en otra. Permite describir los cambios, que otro integrante los revise y comente, y ejecutar las verificaciones automáticas antes de hacer merge.

**5. ¿Qué problemas permite detectar la integración continua?**  
Errores de código y regresiones, pruebas fallidas, dependencias faltantes o incompatibles y conflictos de integración entre los cambios de distintos desarrolladores, todo antes de llegar a `main`.

**6. ¿Cuál es la diferencia entre integración continua y entrega continua?**  
CI integra y prueba automáticamente el código cada vez que hay cambios. La entrega continua va un paso más allá: deja siempre una versión estable, empaquetada y lista para publicarse (por ejemplo, un Release con artefacto).

**7. ¿Qué diferencia existe entre entrega continua y despliegue continuo?**  
En la entrega continua la versión queda lista, pero la publicación a producción requiere una decisión manual. En el despliegue continuo, todo cambio que pasa las pruebas se publica automáticamente a producción, sin intervención humana.

**8. ¿Por qué es importante automatizar las pruebas?**  
Se ejecutan de forma rápida, consistente y en cada cambio, detectan errores temprano (cuando corregirlos es más barato), reducen errores humanos y dan confianza para modificar el sistema.

**9. ¿Qué sucede si se integra código que contiene errores?**  
Los errores llegan a la rama principal y pueden propagarse a producción, afectando a los usuarios, bloqueando a otros desarrolladores y aumentando el costo y el tiempo de corrección. CI y los Pull Requests existen para evitarlo.

**10. ¿Por qué DevOps requiere monitorear una aplicación después de publicarla?**  
Porque una aplicación puede fallar o degradarse en producción por causas que las pruebas no cubrieron (carga, infraestructura, datos reales). El monitoreo detecta caídas y lentitud rápidamente y genera la retroalimentación que alimenta el siguiente ciclo de planificación.

**11. ¿Qué beneficios obtiene una empresa al implementar DevOps?**  
Entregas más rápidas y frecuentes, mayor calidad y menos errores en producción, colaboración entre desarrollo y operaciones, menor trabajo manual, recuperación más rápida ante fallas y trazabilidad de todo lo que se publica.

**12. ¿Cómo podrían mejorar el proceso de desarrollo en una segunda versión?**  
Proteger `main` exigiendo PR aprobado y CI en verde, agregar análisis de cobertura y de estilo (linter), automatizar el despliegue tras CI exitoso, usar una base de datos persistente, añadir pruebas end-to-end y alertas de monitoreo automáticas.
