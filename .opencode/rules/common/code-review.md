# Revisión de cambios

- Revisa solo el diff y su contexto, con rutas relativas y números de línea.
- Comprueba: ausencia de coerción implícita, `respaldo_completo` como `0`/`1`, `PRAGMA foreign_keys = ON` y `busy_timeout`, y que dominio y persistencia no dependan de Tkinter ni de `openpyxl`.
- Comprueba que la documentación vigente (`AGENTS.md`, `docs/ERS.md` y los ADRs) siga coincidiendo con el código.
- No hay umbrales rígidos de cobertura ni bloqueos automáticos por severidad: reporta crítico / mejora / estilo con la corrección concreta.
- Separa lo verificado de lo inferido y cierra con la verificación ejecutada y los pendientes.
- Las reglas locales prevalecen sobre cualquier guía genérica del harness.
