# Seguridad y datos

- El sistema es local y de escritorio: no hay endpoints, usuarios remotos, SICEU ni credenciales de aplicación. No apliques listas de XSS, CSRF ni limitación de tasa.
- No hay secretos en el código; si aparece una credencial en un archivo, repórtala y no la versiones.
- Valida toda entrada externa (Excel, archivos, datos de la UI) en la frontera, con error claro y sin conversiones implícitas.
- SQLite: `PRAGMA foreign_keys = ON`, referencias históricas con `ON DELETE RESTRICT`, `busy_timeout` y reintento ante bloqueos; nunca actives WAL sobre almacenamiento de red.
- Respaldos: `BackupStore` debe producir una copia consistente y devolver la ruta final realmente usada.
- Datos personales (cédulas y RIF) se guardan en forma canónica; el formateo visual es solo al mostrar. No envíes datos fuera del repositorio sin autorización explícita.
