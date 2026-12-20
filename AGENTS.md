# AGENTS.md

## Naturaleza del repo

- Repo principalmente de documentación, con un prototipo de UI en `a.py` (Tkinter/`ttk`, datos de ejemplo; aún sin versionar). No hay build, tests, lint, formateador, CI ni lockfiles. No inventes comandos de verificación; comprueba consistencia entre documentos y usa `git status --short`.

## Estructura y configuración

- `README.md` está en la raíz y enlaza los tres documentos; `docs/` contiene `ERS.md`, `Informe.md` y `Levantamiento.md`.
- `.opencode/` debe permanecer en la raíz: OpenCode descubre ahí los agentes y la configuración del proyecto. No lo muevas a `docs/`.
- `.opencode/opencode.jsonc` fija `default_agent: orchestrator`. `orchestrator` es `mode: primary`; los demás son `subagent` con `external_directory: deny` y alcance limitado al repo.
- `planner.md` existe como subagente de solo lectura, pero `orchestrator.md` no lo incluye en su lista de delegación: invócalo explícitamente si hace falta.

## Roles de los documentos

- `docs/Levantamiento.md` es el detalle: 75 preguntas, estados y rondas `RC-1`..`RC-12` y `RA-1`..`RA-11`. Ante duda de contenido, verifica aquí.
- `docs/Informe.md` es la síntesis del entendimiento y la cobertura.
- `docs/ERS.md` contiene los requisitos `RF-01`..`RF-21`, `RNF-01`..`RNF-10`, `RN-01`..`RN-10`, modelo de datos y trazabilidad.
- `docs/stack.md` es el ADR del stack técnico (Python, uv, Tkinter/ttk, SQLite, openpyxl, PyInstaller `--onedir`) y de la contingencia Windows 7; no modifica el ERS.
- Los enlaces entre documentos son relativos dentro de `docs/`; si renombras un archivo, actualiza también `README.md` y todas las referencias cruzadas.

## Hechos que definen el alcance

- El sistema **no emite constancias ni genera PDF**: el departamento las arma y emite manualmente (RC-10).
- Alcance: solo el núcleo de Turén, todas sus carreras, incluida enfermería con pasantías hospitalarias y comunitarias (RC-12).
- La carrera del estudiante y el título del informe aprobado sí se registran (RC-8 y RC-9).
- No hay integración con SICEU, ni acceso de estudiantes, docentes o empresas; lo usarían unas 3 personas del área.
- RC-11 (quién tiene la última palabra) quedó fuera de alcance por decisión del equipo: no lo presentes como decisión abierta.
- Siguen abiertos nube frente a operación sin conexión, quién paga el alojamiento y quién da soporte. Siguen pendientes de archivo el modelo real de constancia (RA-7) y 2 o 3 archivos Excel (RA-9).
- `CERRADA` no significa `RESPONDIDA`: 52 preguntas se cerraron el 11/12/2026 sin inferir respuestas.

## Convenciones

- Usa `RC-1`..`RC-7` para las confirmaciones de la segunda ronda, `RA-1`..`RA-11` para las respuestas adicionales y `RC-8`..`RC-12` para el cierre. No revivas los nombres antiguos "Confirmación" ni "Falta".
- Fechas en UTC-04:00 (hora estándar de Venezuela); conserva el registro de cambios al modificar documentos.
- El mensaje de WhatsApp ya no está versionado: no lo reintroduzcas ni lo cites como fuente.
- Commits con Conventional Commits en español, por ejemplo `docs(pasantias): ...`. Rama `main`, sin remote configurado: no hagas `push`.
