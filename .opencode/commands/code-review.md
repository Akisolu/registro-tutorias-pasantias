---
description: Revisa el diff local buscando errores, acoplamiento y pérdida de datos.
agent: reviewer
subtask: true
---

Revisa el cambio actual: $ARGUMENTS

1. `git diff --name-only HEAD` y lee el contexto relevante.
2. Aplica `rules/common/code-review.md`, `rules/common/coding-style.md` y `AGENTS.md`.
3. Reporta hallazgos por severidad con ruta relativa, línea y corrección concreta.
4. Cierra con la verificación ejecutada y lo que no pudiste comprobar.

Sin bloqueos automáticos por severidad: el criterio lo aplica quien integra el cambio.
