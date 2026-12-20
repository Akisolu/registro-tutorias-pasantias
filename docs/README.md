# Documentación — Sistema de registro de tutorías de pasantías (Núcleo Turén)

Esta carpeta contiene la fuente de verdad del proyecto: desde el levantamiento inicial hasta las decisiones técnicas que guían la implementación.

## Índice de documentos

| Archivo | Rol | Estado |
|---|---|---|
| `ERS.md` | **Especificación de Requisitos de Software.** Define el alcance, requisitos funcionales (`RF-xx`), no funcionales (`RNF-xx`), reglas de negocio (`RN-xx`) y modelo de datos. | Base vigente (sujeto a decisiones abiertas en §9). |
| `stack.md` | **ADR-001: Stack técnico.** Documenta las elecciones de tecnología (Python + `uv` + Tkinter/`ttk` + SQLite + `openpyxl` + PyInstaller `--onedir`), el principio de *datos soberanos, capa delgada* y la contingencia para Windows 7. | Aceptado para la rama principal. |
| `Informe.md` | **Informe final de levantamiento.** Consolida lo relevado y confirmado en las tres rondas (19/12/2026). | Histórico consolidado. |
| `Levantamiento.md` | **Cuestionario y registro de respuestas.** Contiene las 75 preguntas de la primera ronda, las 18 de la segunda y las 5 de la tercera (`RC-8` a `RC-12`). | Registro histórico (no reabrir las 52 preguntas cerradas). |

## Regla de trabajo (baseline congelado)

- **`ERS.md` y `stack.md` son la referencia activa.** No se reabren las 52 preguntas cerradas de la primera ronda salvo que aparezca un dato nuevo que contradiga una regla de negocio.
- **Datos soberanos, capa delgada.** El activo que debe sobrevivir 10–20 años es el archivo SQLite y su esquema explícito; la interfaz y el empaquetado son reemplazables.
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
- **Decisiones abiertas:** nube frente a operación sin conexión, quién paga el alojamiento / da soporte, quién valida la migración (`E7`) y la política de respaldos (`RNF-10`).