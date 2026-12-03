#!/usr/bin/env bash
# Configura el repositorio en GitHub con la CLI `gh`.
# Requisitos: gh instalado y autenticado (gh auth login).
# Uso: ./scripts/setup_github.sh [public|private]
set -euo pipefail

VIS="${1:-public}"

# Fase 1 - Actividad 1: repositorio
gh repo create TaskManager-DevOps --"$VIS" \
  --description "Sistema web para la gestión de tareas" \
  --source=. --remote=origin --push

# Etiquetas por fase DevOps
for f in Plan Code Build Test Release Deploy Operate Monitor; do
  gh label create "fase:$f" --color 1e3a8a --force
done
gh label create bug --color b91c1c --force

# Fase 1 - Actividad 4: issues (ver docs/issues.md)
crear() { gh issue create --title "$1" --body "$2" --label "$3" >/dev/null && echo "Issue: $1"; }

crear "Crear repositorio TaskManager-DevOps y README" "Repo con descripción y README." "fase:Plan"
crear "Crear tablero GitHub Projects (Board)" "Columnas: Backlog, To Do, In Progress, Review, Done." "fase:Plan"
crear "Redactar historias de usuario HU-01 a HU-08" "Ver docs/historias_usuario.md" "fase:Plan"
crear "Crear la estructura inicial del proyecto" "app.py, templates, static, tests." "fase:Code"
crear "Diseñar la interfaz del sistema" "HTML, CSS y JavaScript." "fase:Code"
crear "Implementar el registro de tareas (RF01)" "HU-01" "fase:Code"
crear "Implementar la consulta de tareas (RF02)" "HU-02" "fase:Code"
crear "Implementar la edición de tareas (RF03)" "HU-03" "fase:Code"
crear "Implementar la eliminación de tareas (RF04)" "HU-04" "fase:Code"
crear "Implementar cambio de estado (RF05)" "HU-05" "fase:Code"
crear "Implementar asignación de prioridad (RF06)" "HU-06" "fase:Code"
crear "Implementar las pruebas unitarias" "tests/test_app.py con pytest." "fase:Test"
crear "Crear workflow de integración continua (ci.yml)" "GitHub Actions + pytest." "fase:Build"
crear "Diseñar matriz de casos de prueba y ejecutarla" "Ver docs/matriz_pruebas.md" "fase:Test"
crear "Preparar documentación y versión estable" "README y docs/." "fase:Release"
crear "Crear Release v1.0.0 y workflow de entrega (cd.yml)" "Tag v1.0.0 + artefacto." "fase:Release"
crear "Desplegar la aplicación en Render" "Ver docs/despliegue.md" "fase:Deploy"
crear "Verificar la aplicación publicada y monitorear" "Ver docs/monitoreo.md" "fase:Monitor"
crear "Documentar resultados, conclusiones y mejoras" "docs/resultados.md" "fase:Operate"

cat <<'EOF'

Pendiente manual (la CLI no lo cubre del todo):
 1. Crear el Project tipo Board en GitHub > Projects y agregar los issues.
    (Campos: Prioridad, Estimación, Fase DevOps, Fecha límite. Asignar responsables.)
 2. Cada integrante trabaja en su rama feature/* y abre Pull Request.
 3. Crear Release v1.0.0: gh release create v1.0.0 --title "Primera versión estable de TaskManager" --generate-notes
 4. Desplegar en Render (docs/despliegue.md).
EOF
