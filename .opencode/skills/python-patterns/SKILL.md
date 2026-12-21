---
name: python-patterns
description: Patrones Python sobrios para datos locales, persistencia explícita e interfaces sin coerción implícita.
---

# Patrones Python del repositorio

- **Tipos explícitos:** usa estructuras claras y contratos formales (`dataclass`, `ABC` o equivalentes del dominio). Prohibidas las conversiones implícitas o silenciosas (`str` -> `int`, `bool(x)` en fronteras, ocultar `None` o vacíos).
- **Fronteras de E/S:** valida y convierte explícitamente al entrar (UI, archivos externos, consultas/escrituras a BD) y propaga errores claros.
- **Persistencia explícita:** activa restricciones relacionales y tiempos de espera configurados, maneja bloqueos de escritura de forma visible y envía valores de estado/banderas explícitamente sin depender de defaults implícitos.
- **UI sin bloqueos:** ejecuta E/S pesada fuera del hilo principal y actualiza widgets solo en el hilo de interfaz.
- **Verificación:** ejecuta linter/formateador, chequeo estático de tipos y pruebas sobre todo el repositorio.