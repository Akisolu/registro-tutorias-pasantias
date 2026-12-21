# AGENTS.md

## Estado real del código

- Repo principalmente documental, con un núcleo de datos implementado: `schema.sql` (esquema físico vigente), `src/domain/ports.py` (dataclasses y ABC), `src/domain/normalizacion.py` (cédula/RIF), `src/infrastructure/` (`SqliteCasoRepository`, `OpenpyxlExcelReader`, `SqliteBackupStore`) y `tests/`. `prototypes/prototype_tkinter.py` sigue siendo un prototipo con datos de ejemplo, sin SQLite ni PDF.
- El entrypoint de `pyproject.toml` (`registro_tutorias_pasantias:main`, en `src/registro_tutorias_pasantias/__init__.py`) es un placeholder que imprime "Hello": no hay aplicación implementada.
- Sin Pydantic: `dataclasses` planos y validadores explícitos. Prohibidas las conversiones implícitas o silenciosas (no castear `str` a `int`, no `bool(...)`, no ocultar `None`/`vacíos`) en `ports.py`, UI, Excel ni SQLite; toda transformación en frontera es explícita y falla con error claro. `respaldo_completo` se envía siempre como `0`/`1` explícitos, sin depender de `DEFAULT 1`.
- `pyproject.toml`: build `uv_build`, `requires-python = ">=3.14"` (`.python-version` = 3.14), `openpyxl>=3.1.5` en runtime y grupo `dev` con `pytest`, `ruff` y `ty`; existe `uv.lock`. Hay `[tool.ruff]` (objetivo `py38` por la contingencia) y `[tool.pytest.ini_options]`, suite en `tests/`, pero aún no hay CI ni pre-commit. Verificación reproducible: `uv run ruff check .`, `uv run ty check .` y `uv run pytest`; las herramientas viven en `.venv/`, sin `PYTHONPATH` ad-hoc.

## Estructura y configuración

- `README.md` raíz y `docs/README.md` enlazan los documentos. `docs/` tiene ERS, Informe, Levantamiento, stack, schema-adr y su README.
- `schema.sql` en la raíz es el único esquema físico y autoritativo; `docs/` no contiene copia del esquema.
- `.opencode/` debe permanecer en la raíz: OpenCode descubre ahí agentes y configuración. `.opencode/opencode.jsonc` fija `default_agent: orchestrator` (primary, sin permisos de `edit`/`shell`/directorio externo y sin modelo fijo). Están presentes los subagentes `architect`, `reader`, `reviewer`, `code-reviewer`, `silent-failure-hunter`, `doc-updater` y `planner`, todos en la lista de delegación del orquestador.
- La memoria de este proyecto son sus documentos (`AGENTS.md`, `docs/ERS.md`, `docs/stack.md`, `docs/schema-adr.md`). No se depende de protocolos de sesión ni de comandos internos de ningún harness; ante conflicto, prevalecen las reglas de este archivo y las del repo.

## Autoridad de los documentos

- `docs/Levantamiento.md`: detalle, 75 preguntas, rondas `RC-1`..`RC-12` y `RA-1`..`RA-11`. Ante duda de contenido, verifica aquí; conserva su `## Registro de cambios` (fechas UTC-04:00) al editarlo.
- `docs/Informe.md`: síntesis del entendimiento y la cobertura.
- `docs/ERS.md`: `RF-01`..`RF-21`, `RNF-01`..`RNF-10`, `RN-01`..`RN-10`, modelo de datos y trazabilidad; autoridad de alcance y requisitos.
- `docs/stack.md` (ADR-001) y `docs/schema-adr.md` (ADR-002): decisiones técnicas; no modifican el ERS. Los cambios de alcance se documentan primero en `ERS.md` (y en `stack.md` si afectan tecnología) antes de tocar código.
- Enlaces relativos dentro de `docs/`; si renombras un archivo, actualiza `README.md`, `docs/README.md` y las referencias cruzadas.

## Esquema físico (verificado en `schema.sql`)

- `caso_tutores` no tiene `id`: PK compuesta `(caso_id, rol)` y además `UNIQUE (caso_id, docente_id)`, cuya pertinencia para roles dobles sigue pendiente de confirmar.
- `idx_casos_lapso` indexa `(anio_academico, lapso_orden)`; `modalidad_pasantia` admite solo NULL, `hospitalaria`, `comunitaria`, `no_aplica` u `otro`; `periodo` es generado `STORED` (exige SQLite >= 3.31) y se activa `PRAGMA foreign_keys = ON`.
- Las referencias históricas usan `ON DELETE RESTRICT` (excepto `caso_tutores.caso_id`, que es CASCADE). `fecha_registro` es dato de negocio en hora local venezolana; `creado_en` es auditoría en UTC que la app convierte a UTC-04:00 al mostrar. No describas como "candidato" o "prototipo" lo que ya está decidido físicamente.
- Principio "datos soberanos, capa delgada": el SQLite debe quedar legible sin UI ni runtime concreto. El horizonte de 10–20 años es aspiración, no garantía; una app futura que sustituya a la actual no es un plan confirmado.
- Sin WAL: no usar WAL sobre SMB/almacenamiento de red para concurrencia multi-PC; no presuponer acceso concurrente multi-PC hasta decidir la topología. En Tkinter, widgets solo en el hilo principal; operaciones largas en workers, resultados por `queue.Queue` consumidos con `after()`; serializar escrituras, no compartir conexiones SQLite entre hilos y manejar `busy_timeout`/`database is locked`.
- Contingencia Windows 7 solo si se confirma: Python 3.8.x, `venv`, `requirements-win7.txt`, sin `uv`; si SQLite < 3.31, sustituir `periodo` por TEXT con CHECK. No asumir que Windows 7 está confirmado.

## Alcance y decisiones

- El sistema **no emite constancias ni genera PDF** (RC-10): el departamento las arma manualmente. Sin SICEU ni acceso de estudiantes, docentes o empresas; unas 3 personas del área.
- Solo núcleo de Turén, todas sus carreras, incluida enfermería hospitalaria y comunitaria (RC-12). Se registran la carrera del estudiante y el título del informe aprobado (RC-8, RC-9).
- RC-11 (quién tiene la última palabra) quedó fuera de alcance por decisión del equipo: no lo presentes como decisión abierta.
- Abiertas: nube vs. operación sin conexión, quién paga el alojamiento y quién da soporte. Pendientes de archivo: modelo real de constancia (RA-7) y 2 o 3 Excel reales (RA-9). E7 quedó sin respuesta y CERRADA en la primera ronda: no infieras quién valida la migración ni reabras la pregunta.
- RNF-09 no fija tiempos de respuesta ni concurrencia; RNF-10 no fija frecuencia de respaldo, recuperación, contraseñas, auditoría ni disponibilidad. No inventes métricas ni cierres.
- `CERRADA` no significa `RESPONDIDA`: 52 preguntas se cerraron el 11/12/2026 sin inferir respuestas.

## Convenciones

- `RC-1`..`RC-7` = confirmaciones de la segunda ronda, `RA-1`..`RA-11` = respuestas adicionales, `RC-8`..`RC-12` = cierre. No revivas "Confirmación" ni "Falta".
- Fechas en UTC-04:00 (hora estándar de Venezuela).
- El mensaje de WhatsApp ya no está versionado: no lo reintroduzcas ni lo cites como fuente.
- Commits con Conventional Commits en español, p. ej. `docs(pasantias): ...`. Rama `main`; existe `origin` hacia GitHub, pero **no hagas `push`** (prohibición vigente).
