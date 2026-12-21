---
description: Ejecuta la verificación local mínima sobre todo el repositorio.
agent: planner
---

Corre y reporta solo lo aplicable al cambio actual en el repo:

1. Linter y formato del proyecto (`ruff check .` y validación de formato si aplica).
2. Chequeo estático de tipos sobre el código del repositorio (`uv run ty check .` o el alcance configurado).
3. Suite de pruebas (`pytest` si existe).
4. Revisión de `git status -s` y comprobación de fronteras entre capas (sin fugas de UI hacia dominio/persistencia).