# AGENTS.md

## Naturaleza del repo

- Repo principalmente de documentación, con un prototipo de UI en `a.py` (Tkinter/`ttk`, datos de ejemplo; aún sin versionar). No hay build, tests, lint, formateador, CI ni lockfiles. No inventes comandos de verificación; comprueba consistencia entre documentos y usa `git status --short`.

## Estructura y configuración

- `README.md` está en la raíz y enlaza los tres documentos; `docs/` contiene `ERS.md`, `Informe.md` y `Levantamiento.md`.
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

- El esquema físico vigente está definido en `schema.sql`: `caso_tutores` no tiene `id` y su clave primaria es `(caso_id, rol)`; el `UNIQUE (caso_id, docente_id)` para roles dobles está pendiente de confirmar. `idx_casos_lapso` indexa `(anio_academico, lapso_orden)`, `modalidad_pasantia` contiene sus valores permitidos, `periodo` es generado `STORED` y se activa `PRAGMA foreign_keys=ON`.
- El esquema conserva `ON DELETE RESTRICT` en referencias históricas y las columnas de fecha/periodo según el diseño. No describas como “candidato” o “prototipo” lo que ya está decidido físicamente; la copia de `docs/schema.sql` debe permanecer idéntica a la raíz.
- Principio de ciclo de vida: sistema sin mantenedor continuo por defecto. El archivo SQLite, su esquema y sus vistas son activos durables; la UI y el runtime son reemplazables. Evita sobreingeniería y dependencias de mantenimiento innecesario.
- SQLite con WAL en SMB/almacenamiento de red no es seguro para concurrencia multi-PC: limitar la operación a una base local o al trabajo por turnos. En Tkinter, ejecutar trabajo prolongado con `threading` y `queue.Queue`, consumir resultados mediante `after()`, serializar escrituras y manejar `busy_timeout`/`database is locked`.
- Contingencia Windows 7, solo si se confirma ese entorno: Python 3.8.x, `venv` y `requirements-win7.txt`; no usar `uv` en esa rama. No asumir que Windows 7 ya está confirmado.

## Hechos que definen el alcance

- El sistema **no emite constancias ni genera PDF**: el departamento las arma y emite manualmente (RC-10).
- Alcance: solo el núcleo de Turén, todas sus carreras, incluida enfermería con pasantías hospitalarias y comunitarias (RC-12).
- La carrera del estudiante y el título del informe aprobado sí se registran (RC-8 y RC-9).
- No hay integración con SICEU, ni acceso de estudiantes, docentes o empresas; lo usarían unas 3 personas del área.
- RC-11 (quién tiene la última palabra) quedó fuera de alcance por decisión del equipo: no lo presentes como decisión abierta.
- Siguen abiertos nube frente a operación sin conexión, quién paga el alojamiento y quién da soporte. Siguen pendientes de archivo el modelo real de constancia (RA-7), 2 o 3 archivos Excel reales (RA-9) y quién valida la migración (E7).
- RNF-09 no especifica métricas de rendimiento; RNF-10 y sus aspectos operativos permanecen no especificados. No inventes métricas ni cierres decisiones abiertas.
- `CERRADA` no significa `RESPONDIDA`: 52 preguntas se cerraron el 11/12/2026 sin inferir respuestas.

## Convenciones

- Usa `RC-1`..`RC-7` para las confirmaciones de la segunda ronda, `RA-1`..`RA-11` para las respuestas adicionales y `RC-8`..`RC-12` para el cierre. No revivas los nombres antiguos "Confirmación" ni "Falta".
- Fechas en UTC-04:00 (hora estándar de Venezuela); conserva el registro de cambios al modificar documentos.
- El mensaje de WhatsApp ya no está versionado: no lo reintroduzcas ni lo cites como fuente.
- Commits con Conventional Commits en español, por ejemplo `docs(pasantias): ...`. Rama `main`, sin remote configurado: no hagas `push`.
