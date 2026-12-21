---
name: error-handling
description: Errores explícitos en fronteras de escritorio, Excel y SQLite, sin fallos silenciosos.
---

- Falla en voz alta: nunca `except: pass`, `return None` para disfrazar un error ni valores por defecto que oculten una falla.
- En fronteras (Tkinter, `openpyxl`, SQLite), valida tipo y contenido antes de usar el valor; convierte de forma explícita y con mensaje claro.
- No uses `bool(x)` sobre cadenas o enteros: `respaldo_completo` se mapea `True -> 1`, `False -> 0` con comprobación estricta.
- Propaga el error con contexto (archivo, fila, columna o parámetro) sin exponer trazas al usuario final.
- Ante `database is locked`, reintenta un número acotado de veces con espera corta; si se agota, informa. No tragues la excepción.
- Los workers de la UI entregan errores por `queue.Queue` y los muestra el hilo principal con `after()`.
