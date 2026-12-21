# Documentación — Sistema de registro de tutorías de pasantías (Núcleo Turén)

Esta carpeta contiene la documentación de referencia del proyecto: desde el levantamiento inicial hasta las decisiones técnicas que guían la implementación. El esquema SQLite autoritativo es `../schema.sql`; en esta carpeta no hay copia del esquema.

## Índice de documentos

| Archivo | Rol | Estado |
|---|---|---|
| `ERS.md` | **Especificación de Requisitos de Software.** Define el alcance, requisitos funcionales (`RF-xx`), no funcionales (`RNF-xx`), reglas de negocio (`RN-xx`) y modelo de datos. | Base vigente (sujeto a decisiones abiertas en §9). |
| `stack.md` | **ADR-001: Stack técnico.** Documenta las elecciones de tecnología (Python + `uv` + Tkinter/`ttk` + SQLite + `openpyxl` + PyInstaller `--onedir`), el principio de *datos soberanos, capa delgada* y la contingencia para Windows 7. | Aceptado para la rama principal. |
| `schema-adr.md` | **ADR-002: Esquema SQLite.** Justifica las decisiones físicas de `schema.sql` y distingue entre candados implementados, validación delegada a la aplicación y pendientes explícitos. | Base aceptada con limitaciones y pendientes explícitos. |
| `Informe.md` | **Informe final de levantamiento.** Consolida lo relevado y confirmado en las tres rondas (19/12/2026). | Histórico consolidado. |
| `Levantamiento.md` | **Cuestionario y registro de respuestas.** Contiene las 75 preguntas de la primera ronda, las 18 de la segunda y las 5 de la tercera (`RC-8` a `RC-12`). | Registro histórico (no reabrir las 52 preguntas cerradas). |

## Regla de trabajo (baseline congelado)

- **`ERS.md` y `stack.md` son la referencia activa.** No se reabren las 52 preguntas cerradas de la primera ronda salvo que aparezca un dato nuevo que contradiga una regla de negocio.
- **Datos soberanos, capa delgada.** Se prioriza que el archivo SQLite y su esquema explícito sigan siendo legibles con independencia de la interfaz, el empaquetado o el runtime. El horizonte de 10–20 años es una aspiración de diseño, no una garantía.
- **Ciclo de vida.** No se presupone mantenimiento continuo ni un ritmo de actualizaciones. Una aplicación futura podría sustituir a la actual, pero no es un plan ni una decisión confirmada; el esquema evita acoplar los datos a una implementación particular.
- **Anti-over-engineering.** Se evitan abstracciones, servicios o candados rígidos que no resuelvan problemas confirmados. Los puertos de dominio existentes delimitan el acceso a repositorios, lectura de Excel y respaldos; no presuponen una infraestructura concreta. Las reglas y excepciones se mantienen en el nivel que aporta valor verificable, sin imponer mantenimiento innecesario sobre el esquema.
- **Validación explícita, sin Pydantic:** `dataclasses` planos y validadores explícitos; prohibidas las conversiones implícitas o silenciosas (`str` a `int`, `bool(...)`, ocultar `None`/vacíos) en `ports.py`, UI, Excel y SQLite. Toda transformación en frontera falla con error claro; `respaldo_completo` viaja como `0`/`1` explícitos.
- **Entorno reproducible:** `uv` con `requires-python = ">=3.14"` y `.python-version` = 3.14; `openpyxl` como dependencia de ejecución, grupo `dev` con `pytest`, `ruff` y `ty`, y `uv.lock` como lockfile. Sin `[tool.*]`, tests, CI ni pre-commit todavía.
- **Cambios de alcance:** cualquier solicitud nueva o comentario de pasillo se documenta primero como cambio en `ERS.md` (y en `stack.md` si afecta tecnología) antes de modificar código.

## Límites explícitos (lo que NO hace el sistema)

- **No emite constancias ni genera PDFs** (RC-10); el departamento las arma, imprime, firma y sella manualmente.
- **No incluye** firmas digitales, códigos QR, numeración ni folios.
- **No se integra con SICEU** ni reemplaza a Excel ni al archivo físico.
- **No gestiona** inscripción, capítulos, horas, asistencia, evaluaciones ni cartas de postulación/culminación.
- **Solo cubre el Núcleo de Turén**, todas sus carreras, incluida enfermería (hospitalaria y comunitaria).
- **La consulta por cédula del docente** muestra todos los periodos acumulados de una vez, sin distinguir rol de tutor.

## Pendientes que condicionan el diseño y la migración

- **Archivos reales de Excel (RA-9):** faltan 2 o 3 archivos de periodos distintos para estimar y ajustar el importador.
- **Modelo físico de constancia (RA-7):** falta un ejemplo real ya emitido para verificar el orden de los datos mostrados en pantalla.
- **Decisiones abiertas:** nube frente a operación sin conexión, quién paga el alojamiento y quién da soporte.
- **Pendientes sin inferir:** modelo real de constancia (RA-7), 2 o 3 archivos Excel reales (RA-9). E7 (quién valida la migración) quedó sin respuesta y CERRADA en la primera ronda; no se reabre ni se infiere responsable. RNF-09 no especifica tiempos de respuesta ni concurrencia; RNF-10 no especifica frecuencia de respaldo, recuperación, contraseñas, auditoría ni disponibilidad.

El esquema no configura WAL. No se debe usar WAL para concurrencia multi-PC sobre SMB/almacenamiento de red. La contingencia Windows 7 no está confirmada.