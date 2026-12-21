---
description: Sincroniza la documentación con el diff real del repositorio.
agent: doc-updater
subtask: true
---

Actualiza la documentación afectada por el cambio: $ARGUMENTS

1. `git diff --name-only` para identificar qué cambió realmente.
2. Toca solo `AGENTS.md`, `README.md`, `docs/README.md` y los documentos de `docs/` que correspondan.
3. Refleja el toolchain real (`uv`, `ruff`, `ty`, `pytest`) y la política de tipos explícitos sin coerciones.
4. No inventes métricas, pendientes cerrados ni estructuras de documentación nuevas.
5. Verifica enlaces relativos y que lo escrito coincida con el código.
