# AGENTS.md

## Naturaleza del repo

- Repo principalmente de documentación, con un prototipo de UI Tkinter/`ttk` en `prototypes/prototype_tkinter.py`. Revisa `pyproject.toml` antes de afirmar qué herramientas de desarrollo están configuradas; no inventes comandos de verificación. Comprueba consistencia entre documentos y usa `git status --short`.

## Estructura y configuración

- `README.md` está en la raíz y enlaza los documentos principales; `docs/` contiene ERS, informe, levantamiento y ADR.
- `schema.sql` en la raíz es el esquema autoritativo; `docs/schema.sql` es su copia documental exacta.
- `src/domain/ports.py` contiene los contratos mínimos del dominio: dataclasses y las ABC `CasoRepository`, `ExcelReader` y `BackupStore`.
- `.opencode/` debe permanecer en la raíz: OpenCode descubre ahí los agentes y la configuración del proyecto. No lo muevas a `docs/`.
- `.opencode/opencode.jsonc` fija `default_agent: orchestrator`. `orchestrator` es `mode: primary`; los demás son `subagent` con `external_directory: deny` y alcance limitado al repo.
- `planner.md` existe como subagente de solo lectura, pero `orchestrator.md` no lo incluye en su lista de delegación: invócalo explícitamente si hace falta.

## Roles de los documentos

- `docs/Levantamiento.md` es el detalle: 75 preguntas, estados y rondas `RC-1`..`RC-12` y `RA-1`..`RA-11`. Ante duda de contenido, verifica aquí.
- `docs/Informe.md` es la síntesis del entendimiento y la cobertura.
- `docs/ERS.md` contiene los requisitos `RF-01`..`RF-21`, `RNF-01`..`RNF-10`, `RN-01`..`RN-10`, modelo de datos y trazabilidad.
- `docs/stack.md` es el ADR del stack técnico (Python, uv, Tkinter/ttk, SQLite, openpyxl, PyInstaller `--onedir`) y de la contingencia Windows 7; no modifica el ERS.
- Los cambios técnicos no modifican `docs/ERS.md`: el ERS sigue siendo la autoridad para alcance y requisitos, no para el estado de implementación.
- Los enlaces entre documentos son relativos dentro de `docs/`; si renombras un archivo, actualiza también `README.md` y todas las referencias cruzadas.

## Estado técnico y principios

- El esquema físico vigente está definido en `schema.sql`: `caso_tutores` no tiene `id` y su clave primaria compuesta es `(caso_id, rol)`; además, el esquema sí contiene `UNIQUE (caso_id, docente_id)`, cuya pertinencia para roles dobles está pendiente de confirmar. `idx_casos_lapso` indexa `(anio_academico, lapso_orden)`, `modalidad_pasantia` contiene sus valores permitidos, `periodo` es generado `STORED` y se activa `PRAGMA foreign_keys=ON`.
- El esquema conserva `ON DELETE RESTRICT` en referencias históricas y las columnas de fecha/periodo según el diseño. No describas como “candidato” o “prototipo” lo que ya está decidido físicamente; la copia de `docs/schema.sql` debe permanecer idéntica a la raíz.
- Principio de diseño: mantener los datos SQLite legibles y utilizables con independencia de una interfaz o runtime concretos; una aplicación futura podría sustituir a la actual, pero no es un plan ni una decisión confirmada. El horizonte de 10–20 años es una aspiración de diseño, no una garantía.
- El esquema no configura ni adopta WAL. No usar WAL sobre SMB/almacenamiento de red para concurrencia multi-PC; hasta que se decida la topología, no presuponer acceso multi-PC concurrente a un archivo SQLite. Para Tkinter, mantener toda interacción con widgets en el hilo principal; ejecutar operaciones prolongadas en workers, devolver resultados mediante `queue.Queue` y consumirlos con `after()`. Serializar escrituras, no compartir conexiones SQLite entre hilos y manejar `busy_timeout`/`database is locked`.
- Contingencia Windows 7, solo si se confirma ese entorno: Python 3.8.x, `venv` y `requirements-win7.txt`; no usar `uv` en esa rama. No asumir que Windows 7 ya está confirmado.

## Hechos que definen el alcance

- El sistema **no emite constancias ni genera PDF**: el departamento las arma y emite manualmente (RC-10).
- Alcance: solo el núcleo de Turén, todas sus carreras, incluida enfermería con pasantías hospitalarias y comunitarias (RC-12).
- La carrera del estudiante y el título del informe aprobado sí se registran (RC-8 y RC-9).
- No hay integración con SICEU, ni acceso de estudiantes, docentes o empresas; lo usarían unas 3 personas del área.
- RC-11 (quién tiene la última palabra) quedó fuera de alcance por decisión del equipo: no lo presentes como decisión abierta.
- Siguen abiertos nube frente a operación sin conexión, quién paga el alojamiento y quién da soporte. Siguen pendientes de archivo el modelo real de constancia (RA-7) y 2 o 3 archivos Excel reales (RA-9). E7 quedó sin respuesta y CERRADA en la primera ronda; no se infiere quién valida la migración ni se reabre esa pregunta.
- RNF-09 no especifica tiempos de respuesta ni concurrencia. RNF-10 deja sin especificar frecuencia de respaldo, recuperación, contraseñas, auditoría y disponibilidad; soporte continúa como asunto abierto. No inventes métricas ni cierres decisiones abiertas.
- `CERRADA` no significa `RESPONDIDA`: 52 preguntas se cerraron el 11/12/2026 sin inferir respuestas.

## Convenciones

- Usa `RC-1`..`RC-7` para las confirmaciones de la segunda ronda, `RA-1`..`RA-11` para las respuestas adicionales y `RC-8`..`RC-12` para el cierre. No revivas los nombres antiguos "Confirmación" ni "Falta".
- Fechas en UTC-04:00 (hora estándar de Venezuela); conserva el registro de cambios al modificar documentos.
- El mensaje de WhatsApp ya no está versionado: no lo reintroduzcas ni lo cites como fuente.
- Commits con Conventional Commits en español, por ejemplo `docs(pasantias): ...`. Rama `main`, sin remote configurado: no hagas `push`.
