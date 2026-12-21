# Estilo de código

- Nombres en `snake_case` para variables, funciones y módulos; `PascalCase` para clases; constantes en `UPPER_SNAKE_CASE`. Esto es Python, no TypeScript.
- `dataclasses` planos y `ABC` en el dominio; sin Pydantic y sin validación oculta dentro de las clases.
- Prohibidas las conversiones silenciosas: no castear `str` a `int`, no `bool(x)` en fronteras, no ocultar `None` o vacíos. Toda transformación es explícita y falla con error claro.
- Prioriza KISS, DRY y YAGNI sobre abstracciones especulativas.
- Mantén la separación por capas: el dominio y SQLite no importan Tkinter; la UI no contiene reglas de negocio.

## Escalera de cambio mínimo

Recorre la escalera y detente en el primer peldaño que resuelve el problema:

1. **Sin cambio**: la capacidad ya existe; señálala.
2. **Borrado**: eliminar código resuelve el caso.
3. **Una línea**: arreglo mínimo en la causa raíz, nunca en el síntoma.
4. **Cambio local**: una función o archivo, con lo ya importado.
5. **Costura existente**: extiende una abstracción que ya existe.
6. **Unidad nueva**: función o módulo nuevo solo si los peldaños 1-5 fallan.
7. **Abstracción o dependencia nueva**: último recurso, justificado.

El suelo no se negocia: manejo de errores, validación en fronteras, pruebas del comportamiento cambiado, limpieza de recursos e invariantes documentados. Una versión "más simple" que pierde uno de estos está rota.
