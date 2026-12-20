# Especificación de Requisitos de Software (SRS) — Sistema de registro de tutorías de pasantías

**Fecha de emisión:** 19/12/2026
**Zona horaria:** UTC-04:00 (hora estándar de Venezuela).

## 1. Introducción

### 1.1 Propósito del documento

Este documento registra los requisitos de software del sistema de registro de tutorías de pasantías, derivados exclusivamente del levantamiento de información y de la confirmación de entendimiento.

Sirve de base para la fase de diseño una vez resueltas las decisiones abiertas.

No incorpora datos de otras fuentes.

**Nota de revisión física (20/12/2026):** este documento define requisitos y reglas; no certifica por sí solo que cada requisito esté implementado en el esquema físico. La revisión de `schema.sql` distinguió los requisitos vigentes de los candados todavía pendientes: RN-02 requiere exactamente tres tutores por caso, pero el esquema actual permite casos sin asignaciones y admite `otro`; el esquema tampoco registra quién carga ni quién decide las asignaciones.

### 1.2 Alcance

El sistema registra las tutorías de pasantía por periodo, con foco en los docentes.

El sistema consulta por cédula del docente y muestra un consolidado de todos los periodos acumulados.

El sistema resguarda la información para que el departamento emita la constancia de forma manual.

El sistema migra el histórico de periodos pasados desde Excel.

El sistema cubre solo el núcleo de Turén, todas sus carreras, incluida enfermería (RC-12).

El sistema no inscribe estudiantes ni gestiona todo el proceso de la pasantía.

El sistema no emite constancia alguna: el departamento las emite de forma manual (RC-10).

### 1.3 Definiciones

- **SICEU:** sigla con la que las fuentes denominan al sistema de inscripción; su denominación completa no consta en los documentos.
- **Tutor académico:** uno de los tres tutores registrados por caso, con peso prioritario para la constancia de ascenso.
- **Tutor metodológico:** uno de los tres tutores registrados por caso, vinculado a la revisión del informe por fases.
- **Tutor institucional:** uno de los tres tutores registrados por caso; su constancia casi no se solicita.
- **Constancia:** documento que se arma de forma manual con la información resguardada por el sistema; se imprime, se firma y se sella con sello húmedo.
- **Periodo:** unidad académica en que un docente fue tutor; el consolidado acumula todos los periodos registrados para una cédula.
- **Excel como fuente histórica:** archivos con el histórico de periodos pasados, ubicados en los equipos de la universidad; el sistema no reemplaza al Excel ni al archivo físico.

### 1.4 Referencias

- `Informe.md` — informe final de levantamiento, fecha de emisión 19/12/2026.
- `Levantamiento.md` — cuestionario de 75 preguntas, respuestas de la Prof. Ana Ehresmann y segunda ronda integrada el 19/12/2026.
- Segunda ronda de confirmación del entendimiento (19/12/2026): 18 respuestas de la Prof. Ana Ehresmann, integradas en `Levantamiento.md`.
- Tercera ronda de cierre de confirmaciones rápidas (19/12/2026 22:45:14 -04:00): cinco respuestas de la Prof. Ana Ehresmann (RC-8 a RC-12), integradas en `Levantamiento.md`.

### 1.5 Convenciones

- Los requisitos funcionales se identifican con `RF-xx`.
- Los requisitos no funcionales se identifican con `RNF-xx`.
- Las reglas de negocio se identifican con `RN-xx`.
- La columna **Origen** usa referencias tipo `RC-1` a `RC-12`, `RA-1` a `RA-11` y números de pregunta `1` a `75` del cuestionario.
- La columna **Estado** usa los valores `Decidido`, `Decisión abierta` y `Pendiente de archivo`.
- Cuando las fuentes no dan el dato, se escribe literalmente `No especificado en las fuentes` o `Decisión abierta`.
- La carrera del estudiante y el título del informe aprobado quedaron confirmados como datos a registrar (RC-8 y RC-9).

## 2. Descripción general

### 2.1 Perspectiva

El sistema es independiente y complementario de Excel; no lo reemplaza y el archivo físico se mantiene.

El sistema no se integra con SICEU y la pasantía no se carga en SICEU.

Los informes se entregan en CD: uno queda en biblioteca y otro en el departamento.

### 2.2 Función prioritaria

Respaldar la emisión manual de constancias de tutoría para docentes, evitando revisar carpeta por carpeta.

El caso de mayor peso es la constancia del tutor académico para su ascenso.

### 2.3 Usuarios

El sistema lo usarían unas 3 personas:

- Coordinador académico.
- Responsable de pasantías.
- Personal de apoyo administrativo.

No hay acceso de estudiantes, docentes ni empresas.

### 2.4 Restricciones y supuestos

La migración se hace desde los Excel en equipos de la universidad.

La migración está sujeta a que existan respaldos recuperables.

La migración está sujeta a la reincorporación de personal para sacar los archivos de las PC de la universidad.

Se desconoce la estructura real de los archivos Excel.

## 3. Requisitos funcionales

| ID | Enunciado (verificable) | Criterio de aceptación | Origen | Estado |
|---|---|---|---|---|
| RF-01 | El sistema debe registrar cada caso una sola vez por periodo. | Al consultar un periodo no aparece el mismo caso duplicado. | Planteamiento inicial «Qué haría el sistema»; RC-1 | Decidido |
| RF-02 | El sistema debe registrar del estudiante: cédula, nombres, apellidos y carrera. | Un caso consultado muestra los cuatro datos. | Planteamiento inicial «Qué guardaría»; G3 (pregunta 58); RC-8 | Decidido |
| RF-03 | El sistema debe registrar del docente: cédula, nombres y apellidos. | Un tutor consultado muestra los tres datos. | Planteamiento inicial «Qué guardaría»; G3 (pregunta 59) | Decidido |
| RF-04 | El sistema debe registrar del caso: título del informe aprobado, periodo, fecha y empresa. | Un caso consultado muestra los cuatro datos. | Planteamiento inicial «Qué guardaría»; pregunta 22; RC-9 | Decidido |
| RF-05 | El sistema debe registrar de la empresa: RIF, nombre y dirección. | Una empresa consultada muestra los tres datos. | RC-2; RA-5; B5 (pregunta 16) | Decidido |
| RF-06 | El sistema debe registrar tres tutores por caso, con rol académico, metodológico e institucional. | Cada caso muestra tres tutores, cada uno con su rol indicado. | Planteamiento inicial «Qué haría el sistema»; pregunta 22; Informe.md §3 | Decidido |
| RF-07 | El sistema debe permitir la consulta por cédula del docente y mostrar todos los periodos acumulados de una vez. | Al ingresar una cédula, el cuadro incluye todos los periodos registrados para ese docente en una sola consulta. | RA-8; D7 (pregunta 37); G6 (pregunta 62) | Decidido |
| RF-08 | La consulta no debe distinguir el rol del tutor. | El resultado no separa ni filtra por tutor académico, metodológico o institucional. | RA-8 | Decidido |
| RF-09 | El sistema debe mostrar en un cuadro: nombre del estudiante, cédula, título del informe y periodo académico en que fue tutor. | Al consultar una cédula, el cuadro contiene esas cuatro columnas. | G3 (pregunta 58); G6 (pregunta 62); Informe.md §11; RC-9 | Decidido |
| RF-10 | El sistema debe resguardar la información para que el departamento emita la constancia manualmente y no debe generar el PDF de la constancia. | La información consultada queda disponible para que el departamento arme la constancia a mano; el sistema no produce un archivo PDF de constancia. | RA-6; RC-5; D8 (pregunta 38); RC-10 | Decidido |
| RF-11 | El sistema no debe emitir constancia alguna y debe registrar los tres tipos de tutoría docente: académico, metodológico e institucional. | No existe ninguna función de emisión de constancias en el sistema; se registran los tres tipos de tutoría como datos del caso, sin constancias para estudiantes. | RA-7; RC-6; D6 (pregunta 36); RC-10 | Decidido |
| RF-12 | La constancia debe imprimirse, firmarse y sellarse con sello húmedo; no debe llevar firma digital ni código QR ni numeración ni folio; las correcciones se hacen reemitiendo. | El departamento arma y emite la constancia manualmente (RC-10): se imprime, se firma y se sella con sello húmedo, sin firma digital, QR, numeración ni folio; ante un error se guarda la original y se emite nuevamente. | D8 (pregunta 38); RC-5; D3 (pregunta 33); D9 (pregunta 39); Planteamiento inicial «Las constancias»; RC-10 | Decidido |
| RF-13 | El sistema debe migrar el histórico de periodos pasados desde los Excel, según respaldos recuperables y reincorporación de personal. | Los periodos pasados quedan registrados a partir de los archivos recuperados, una vez reincorporado el personal que los extrae de las PC de la universidad. | RC-7; RA-9; E2/E6 (pregunta 42); E6 (pregunta 46) | Decidido |
| RF-14 | El acceso al sistema debe estar restringido al área; lo usarían unas 3 personas. | Solo los tres roles del área pueden acceder; no hay acceso para estudiantes, docentes ni empresas. | RA-3; RC-4; H1 (pregunta 65); Planteamiento inicial «Qué NO haría» | Decidido |
| RF-15 | La carga de casos debe hacerla el responsable de área o el coordinador de pasantías. | Los casos registrados quedan asociados a la carga realizada por esos roles. | RA-1 | Decidido |
| RF-16 | El sistema debe registrar la asignación de tutores decidida por el responsable de pasantías y el coordinador de carrera. | Cada caso muestra la asignación de tutores acordada por esos dos roles; el sistema no la asigna automáticamente. | RA-2; B6 (pregunta 17) | Decidido |
| RF-17 | El sistema debe incluir enfermería, distinguiendo pasantías hospitalarias y comunitarias. | Los casos de enfermería pueden registrarse con tipo hospitalario o comunitario. | RA-10; A5 (pregunta 5); A6 (pregunta 6) | Decidido |
| RF-18 | El sistema no debe incluir cartas de culminación ni carta de postulación, y no debe gestionar capítulos, horas, asistencia ni evaluaciones. | No existen funciones para esos documentos ni para ese seguimiento. | RA-11; Planteamiento inicial «Qué NO haría»; RC-1; preguntas 22 a 27 | Decidido |
| RF-19 | El sistema debe respaldar la información para no depender de un solo equipo. | La información sigue disponible ante el daño de un equipo. | Planteamiento inicial «Qué haría el sistema» y «Dónde funcionaría»; F4 (pregunta 51) | Decidido |
| RF-20 | Cuando no aparece la información de un docente, la constancia se deja pendiente porque no hay respaldo. | Ante la ausencia de datos de un docente, el registro queda en estado pendiente y no se emite la constancia. | RA-4; planteamiento inicial pregunta 11 | Decidido |
| RF-21 | El sistema debe cubrir solo el núcleo de Turén, todas sus carreras, incluida enfermería. | El sistema registra casos del núcleo de Turén, incluidos los de enfermería, y no registra casos de otros núcleos. | RC-12 | Decidido |

## 4. Requisitos no funcionales

| ID | Enunciado | Origen | Estado |
|---|---|---|---|
| RNF-01 | Alcance de acceso: solo el área, unas 3 personas. | RA-3; RC-4 | Decidido |
| RNF-02 | La constancia no lleva firma digital; muy poco se usa. | D8 (pregunta 38); RC-5 | Decidido |
| RNF-03 | La constancia no tiene verificación por código QR. | D8 (pregunta 38); RC-5 | Decidido |
| RNF-04 | La constancia lleva sello húmedo. | D8 (pregunta 38); RC-5 | Decidido |
| RNF-05 | La constancia no lleva numeración ni folio. | D3 (pregunta 33) | Decidido |
| RNF-06 | Se respalda la información para no perderla si se daña un equipo. | Planteamiento inicial «Dónde funcionaría»; F4 | Decidido |
| RNF-07 | Se prefiere alojamiento gratuito. | H2/H3 (pregunta 66) | Decidido en la preferencia |
| RNF-08 | El sistema no se integra con SICEU ni carga la pasantía en ese sistema. | A7 (pregunta 64); RC-3 | Decidido |
| RNF-09 | Rendimiento (tiempos de respuesta y concurrencia): No especificado en las fuentes. | No especificado en las fuentes | No especificado en las fuentes |
| RNF-10 | Frecuencia de respaldo, recuperación, contraseñas, auditoría, disponibilidad y soporte: No especificado en las fuentes. | H4/H5 (pregunta 68); G3 (pregunta 58); H2/H3 (pregunta 67) | No especificado en las fuentes / Decisión abierta |

La modalidad nube frente a operación sin conexión no se registra como requisito; se trata en la sección 9 como decisión abierta.

## 5. Modelo de datos

**Estudiante**

| Campo | Origen |
|---|---|
| Cédula | Planteamiento inicial «Qué guardaría»; G3 (pregunta 59) |
| Nombres | Planteamiento inicial «Qué guardaría»; G3 (pregunta 59) |
| Apellidos | Planteamiento inicial «Qué guardaría»; G3 (pregunta 59) |
| Carrera | Planteamiento inicial «Qué guardaría»; RC-8 |

**Docente**

| Campo | Origen |
|---|---|
| Cédula | Planteamiento inicial «Qué guardaría»; G3 |
| Nombres | Planteamiento inicial «Qué guardaría»; G3 |
| Apellidos | Planteamiento inicial «Qué guardaría»; G3 |

**Tutores**

| Campo | Origen |
|---|---|
| Cédula del tutor académico | Planteamiento inicial «Qué guardaría»; G3 |
| Nombres del tutor académico | Planteamiento inicial «Qué guardaría»; G3 |
| Apellidos del tutor académico | Planteamiento inicial «Qué guardaría»; G3 |
| Cédula del tutor metodológico | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Nombres del tutor metodológico | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Apellidos del tutor metodológico | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Cédula del tutor institucional | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Nombres del tutor institucional | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Apellidos del tutor institucional | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Rol (académico, metodológico o institucional) | Planteamiento inicial «Qué guardaría»; pregunta 22; Informe.md §3 |

**Caso**

| Campo | Origen |
|---|---|
| Título del informe aprobado | Planteamiento inicial «Qué guardaría»; pregunta 22; RC-9 |
| Periodo académico | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Fecha | Planteamiento inicial «Qué guardaría»; pregunta 22 |
| Empresa | Planteamiento inicial «Qué guardaría»; pregunta 22 |

**Empresa**

| Campo | Origen |
|---|---|
| RIF | RC-2; RA-5; B5 (pregunta 16) |
| Nombre | RC-2; RA-5 |
| Dirección | RC-2; RA-5 |

Nota: la carrera del estudiante quedó confirmada como dato a registrar por RC-8 y el título del informe aprobado por RC-9.

## 6. Interfaces

### 6.1 Entradas

- Carga manual de casos: estudiante, carrera, empresa, periodo, título del informe y los tres tutores con su rol.
- Carga manual realizada por el responsable de área o el coordinador de pasantías.
- Registro manual de la asignación de tutores decidida por el responsable de pasantías y el coordinador de carrera.
- Importación desde Excel para el histórico de periodos pasados, condicionada a recibir los archivos reales y a que existan respaldos recuperables y personal reincorporado.

### 6.2 Salidas

- Cuadro en pantalla con nombre del estudiante, cédula, título del informe y periodo académico en que fue tutor.
- Consolidado de todos los periodos acumulados al consultar por cédula del docente, sin distinguir el rol del tutor.
- Información resguardada para armar la constancia manualmente.

El sistema no genera una salida PDF de la constancia.

## 7. Reglas de negocio

| ID | Regla | Origen | Estado |
|---|---|---|---|
| RN-01 | Cada caso se registra una sola vez por periodo. | Planteamiento inicial «Qué haría el sistema»; RC-1 | Decidido |
| RN-02 | Todo caso registra tres tutores con rol académico, metodológico e institucional. | Planteamiento inicial «Qué haría el sistema»; pregunta 22 | Decidido |
| RN-03 | La asignación de tutores la deciden el responsable de pasantías y el coordinador de carrera; el sistema solo la registra. | RA-2 | Decidido |
| RN-04 | La consulta por cédula muestra todos los periodos acumulados del docente. | RA-8 | Decidido |
| RN-05 | La consulta no distingue si el docente fue tutor académico, metodológico o institucional. | RA-8 | Decidido |
| RN-06 | El sistema resguarda la información, no emite constancias y no genera el PDF de la constancia; el departamento emite la constancia de forma manual. | RA-6; RC-5; RC-10 | Decidido |
| RN-07 | La constancia se imprime, se firma y se sella con sello húmedo; no lleva firma digital ni QR. | D8; RC-5 | Decidido |
| RN-08 | La constancia no lleva numeración ni folio; ante un error se guarda la original y se emite nuevamente. | D3; D9 | Decidido |
| RN-09 | El sistema no emite constancias para estudiantes ni para ningún destinatario; el departamento emite manualmente las constancias a la empresa, al tutor académico y al tutor institucional; las cartas de culminación y de postulación quedan fuera. | RA-7; RA-11; RC-10 | Decidido |
| RN-10 | Si no aparece la información de un docente, la constancia se deja pendiente por falta de respaldo. | RA-4; planteamiento inicial pregunta 11 | Decidido |

## 8. Migración del histórico

- El histórico a migrar son los periodos pasados registrados hoy en Excel. (RC-7; E6, pregunta 46)
- Los archivos están en los equipos de la universidad. (RA-9)
- La migración depende de que existan respaldos recuperables. (E2/E6; RA-9)
- La migración depende de la reincorporación de personal para sacar los archivos de las PC de la universidad. (RA-9)
- El error más grave registrado es cuando se dañan los equipos. (F4, pregunta 51)
- No se indicó cuántos archivos hay, desde qué año ni quién los custodia. (E2, pregunta 42)
- Se desconoce la estructura real de los archivos Excel y si comparten estructura. (E3, pregunta 43)
- Falta recibir 2 o 3 archivos Excel de periodos distintos para estimar el esfuerzo exacto de carga. (RA-9; E3)
- E7 quedó sin respuesta y CERRADA en la primera ronda; no se infiere quién valida que la migración quedó correcta. (pregunta 47)
- No se inventan cantidades ni años adicionales a los registrados en las fuentes.

## 9. Decisiones pendientes y restricciones abiertas

- **Escala y costo previstos.** Se prefiere alojamiento gratuito y hay unos 100 estudiantes proyectados para el periodo I-2027. Impacto: viabilidad del modelo de costo. Estado: preferencia registrada; responsable del pago en decisión abierta (H2/H3, pregunta 66; E1, pregunta 41; pregunta 67).
- **Nube frente a operación sin conexión.** El criterio H11 (pregunta 75) mencionaba la nube y la pregunta 69 mencionaba operar sin conexión, pero el tema se omitió del planteamiento inicial por decisión del equipo y no se resolvió en la segunda ronda. Impacto: define la modalidad de despliegue; no se escribe como requisito. Estado: Decisión abierta.
- **Quién paga el alojamiento y quién da soporte.** La pregunta 67 quedó parcial y cerrada; solo consta que la administración la haría quien esté en su momento como responsable del área. Impacto: viabilidad operativa y modelo de costo. Estado: Decisión abierta.
- **Modelos reales de constancia.** Falta adjuntar un modelo real ya emitido para respetar campos y redacción. Impacto: definición exacta de campos y texto de la salida manual. Estado: Pendiente de archivo.
- **2 o 3 archivos Excel reales.** Faltan versiones reales de periodos distintos. Impacto: estimación del esfuerzo de migración. Estado: Pendiente de archivo.

### Cerradas o fuera de alcance (tercera ronda)

- **Carrera del estudiante (RC-8).** Sí debe incluirse como dato del estudiante. Estado: Decidido.
- **Título del informe aprobado (RC-9).** Sí se guarda como dato del caso. Estado: Decidido.
- **Quién firma y quién tiene la última palabra (RC-11).** Fuera de alcance por decisión del equipo: la última palabra no se incorpora. Quien firma la constancia sigue siendo el responsable del área (pregunta 32). Estado: Decidido en lo que consta; fuera de alcance en lo omitido.
- **Emisión de constancias (RC-10).** El sistema no emite constancia alguna ni genera el PDF; el departamento las emite de forma manual y los tres tipos de tutoría docente son datos registrados. Estado: Decidido.
- **Ámbito: solo el núcleo de Turén (RC-12).** Todas las carreras del núcleo de Turén, incluida enfermería. Estado: Decidido.

## 10. Criterios de aceptación y trazabilidad

| Requisito | Origen | Estado |
|---|---|---|
| RF-01 | Planteamiento inicial; RC-1 | Decidido |
| RF-02 | Planteamiento inicial; G3 (pregunta 58); RC-8 | Decidido |
| RF-03 | Planteamiento inicial; G3 | Decidido |
| RF-04 | Planteamiento inicial; pregunta 22; RC-9 | Decidido |
| RF-05 | RC-2; RA-5; pregunta 16 | Decidido |
| RF-06 | Planteamiento inicial; pregunta 22; Informe.md §3 | Decidido |
| RF-07 | RA-8; pregunta 37; pregunta 62 | Decidido |
| RF-08 | RA-8 | Decidido |
| RF-09 | G3 (pregunta 58); G6 (pregunta 62); Informe.md §11; RC-9 | Decidido |
| RF-10 | RA-6; RC-5; pregunta 38; RC-10 | Decidido |
| RF-11 | RA-7; RC-6; pregunta 36; RC-10 | Decidido |
| RF-12 | pregunta 38; RC-5; pregunta 33; pregunta 39; planteamiento inicial; RC-10 | Decidido |
| RF-13 | RC-7; RA-9; pregunta 42; pregunta 46 | Decidido |
| RF-14 | RA-3; RC-4; pregunta 65; planteamiento inicial | Decidido |
| RF-15 | RA-1 | Decidido |
| RF-16 | RA-2; pregunta 17 | Decidido |
| RF-17 | RA-10; preguntas 5 y 6; RC-12 | Decidido |
| RF-18 | RA-11; Planteamiento inicial; RC-1; preguntas 22 a 27 | Decidido |
| RF-19 | Planteamiento inicial; F4 | Decidido |
| RF-20 | RA-4; planteamiento inicial pregunta 11 | Decidido |
| RF-21 | RC-12 | Decidido |

### Trazabilidad de requisitos no funcionales

| Requisito | Origen | Estado |
|---|---|---|
| RNF-01 | RA-3; RC-4 | Decidido |
| RNF-02 | D8 (pregunta 38); RC-5 | Decidido |
| RNF-03 | D8 (pregunta 38); RC-5 | Decidido |
| RNF-04 | D8 (pregunta 38); RC-5 | Decidido |
| RNF-05 | D3 (pregunta 33) | Decidido |
| RNF-06 | Planteamiento inicial «Dónde funcionaría»; F4 | Decidido |
| RNF-07 | H2/H3 (pregunta 66) | Decidido en la preferencia |
| RNF-08 | A7 (pregunta 64); RC-3 | Decidido |
| RNF-09 | No especificado en las fuentes | No especificado en las fuentes |
| RNF-10 | H4/H5 (pregunta 68); G3 (pregunta 58); H2/H3 (pregunta 67) | No especificado en las fuentes / Decisión abierta |

### Trazabilidad de reglas de negocio

| Regla | Origen | Estado |
|---|---|---|
| RN-01 | Planteamiento inicial «Qué haría el sistema»; RC-1 | Decidido |
| RN-02 | Planteamiento inicial «Qué haría el sistema»; pregunta 22 | Decidido |
| RN-03 | RA-2 | Decidido |
| RN-04 | RA-8 | Decidido |
| RN-05 | RA-8 | Decidido |
| RN-06 | RA-6; RC-5; RC-10 | Decidido |
| RN-07 | D8; RC-5 | Decidido |
| RN-08 | D3; D9 | Decidido |
| RN-09 | RA-7; RA-11; RC-10 | Decidido |
| RN-10 | RA-4; planteamiento inicial pregunta 11 | Decidido |

### Resumen de cobertura del levantamiento

- Primera ronda: 75 preguntas — 23 respondidas, 22 parciales, 30 pendientes; las 52 parciales o pendientes quedaron cerradas el 11/12/2026 y no se reabren formalmente.
- Segunda ronda: 18 preguntas — 16 completas (incluye reclasificadas), 2 incompletas solo por entrega pendiente de archivos, 0 sin respuesta.
- Tercera ronda: 5 respuestas (RC-8 a RC-12) — 4 decisiones y 1 tema omitido por decisión del equipo.

### Criterios de aceptación registrados

- Se guarda la información del tutor académico, metodológico e institucional; la modalidad de despliegue queda sujeta a la decisión abierta.
- La prioridad operativa es la constancia del tutor académico para ascenso, emitida manualmente por el departamento con la información resguardada (RC-10).
- El ámbito queda limitado al núcleo de Turén, todas sus carreras, incluida enfermería (RC-12).
- La búsqueda por cédula muestra todos los periodos acumulados de una vez, sin distinguir el rol del tutor.
- El cuadro muestra nombre del estudiante, cédula, título del informe y periodo académico en que fue tutor.
- El sistema resguarda la información y el departamento emite la constancia manualmente, sin generación de PDF desde el sistema (RC-10).
- Se incluye a enfermería con pasantías hospitalarias y comunitarias.
- El sistema registra los tres tipos de tutoría docente como datos del caso y no emite constancia alguna (RC-10).
- El sistema no se integra con SICEU ni reemplaza a Excel.
- Las cartas de culminación y de postulación quedan fuera.

## Apéndice. Fuentes

- `Levantamiento.md` — cuestionario creado el 10/12/2026; respuestas recibidas el 11/12/2026; cierre de preguntas parciales y pendientes el 11/12/2026; segunda ronda integrada el 19/12/2026.
- Segunda ronda de confirmación del entendimiento, recibida el 19/12/2026 (18 respuestas: 16 completas, 2 incompletas por entrega de archivos, 0 sin respuesta), integrada en `Levantamiento.md`.
- Tercera ronda de cierre de confirmaciones rápidas, recibida el 19/12/2026 22:45:14 -04:00 (5 respuestas: RC-8 a RC-12; 4 decisiones y 1 tema omitido por decisión del equipo), integrada en `Levantamiento.md`.
- `Informe.md` — fecha de emisión 19/12/2026; consolida lo relevado y confirmado sin incorporar otras fuentes.
- Zona horaria de las marcas: UTC-04:00 (hora estándar de Venezuela).

La SRS queda lista para la fase de diseño una vez resueltas las decisiones abiertas.
