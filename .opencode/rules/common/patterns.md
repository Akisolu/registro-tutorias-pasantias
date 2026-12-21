# Patrones del repositorio

- Persistencia detrás de `CasoRepository` (`ABC` en `src/domain/ports.py`); la implementación SQLite hace el mapeo explícito a `schema.sql`.
- Fuentes de datos detrás de `ExcelReader` (`openpyxl` en modo `read_only=True`, con validación antes de construir `CasoPasantia`).
- Respaldos detrás de `BackupStore`, que devuelve la ruta final usada.
- La normalización de cédula y RIF es una función pura compartida por la UI y el importador; el formateo visual pertenece a la UI.
- Sin envelope de API, sin paginación y sin repositorios genéricos `findAll`/`findById`: operan unas tres personas en un equipo local.
- Reutiliza o adapta una solución probada antes de escribir código nuevo.
