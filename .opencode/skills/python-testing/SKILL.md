---
name: python-testing
description: Pruebas deterministas para contratos, persistencia explícita y fronteras de E/S.
---

- Usa `pytest` con bases temporales (`tmp_path`): cada prueba crea su propio archivo SQLite y aplica `schema.sql`.
- Verifica contratos: normalización de cédula/RIF, `respaldo_completo` como `0`/`1` explícitos y `rol='otro'` con y sin nota.
- Cubre bloqueos de escritura: simula `database is locked` y comprueba el reintento; no dependas de timing real.
- Valida la frontera de Excel: cabeceras ausentes, tipos inesperados y fechas inválidas fallan con error claro antes de construir `CasoPasantia`.
- Sin porcentajes fijos de cobertura: cada prueba debe defender un comportamiento observable.
- Prefiere reutilizar o adaptar una solución probada antes de escribir código nuevo.
