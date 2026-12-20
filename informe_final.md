# Informe final de levantamiento de información — Sistema de pasantías

**Fecha de emisión:** 19/12/2026

**Zona horaria:** UTC-04:00 (hora estándar de Venezuela).

**Propósito:** registrar lo relevado y lo confirmado para servir de base al alcance del sistema de pasantías.

## Documentos fuente

- `levantamiento_de_informacion.md` — cuestionario de 75 preguntas, respuestas de la Prof. Ana Ehresmann y segunda ronda de confirmación integrada el 19/12/2026.
- `entendimiento_pasantias_whatsapp.txt` — mensaje de WhatsApp con lo entendido y las 18 preguntas de confirmación enviadas a la Prof. Ana Ehresmann.

Nota: este informe no incorpora datos de otras fuentes. Las cifras y los estados proceden solo de los dos documentos anteriores. Todo punto se presenta como **decidido**, **pendiente de archivo** o **abierto**, sin presentar como cerrado lo que no lo está. Las referencias C1 a C7 y Falta 1 a Falta 11 corresponden a la segunda ronda; las referencias A1 a H11 y la numeración 1 a 75, a la primera.

### Siglas y referencias

- SICEU: sigla con la que las fuentes denominan al sistema de inscripción; su denominación completa no consta en los documentos.
- PDF: formato de documento portable, por sus siglas en inglés.
- QR: código de respuesta rápida.
- RIF: Registro de Identificación Fiscal, según el uso corriente del término.
- CD: disco compacto.
- UTC-04:00: hora estándar de Venezuela.

---

## 1. Resumen ejecutivo

**Problema.** Emitir constancias de tutoría obliga a revisar documento por documento, carpeta por carpeta, para reconstruir en qué trabajos fue tutor un docente.

- El proceso actual funciona, pero es muy lento.
- La mayor queja de los tutores es que, al revisar para la constancia, la información no está completa y quedan sin ese requisito.
- No se ha intentado resolverlo con otra herramienta: siempre se ha hecho de forma tradicional.
- La pérdida de información más grave ocurre cuando se dañan los equipos.

**Función prioritaria.** Registrar las tutorías de pasantía por periodo para docentes y consultar por cédula del docente, obteniendo un consolidado en cuadro de todos los periodos acumulados sin revisar carpeta por carpeta.

- El caso de mayor peso es la constancia del tutor académico para su ascenso.

**Decisión de alcance (decidido).** El enfoque es el registro de tutorías para docentes; no hay inscripción de estudiantes ni gestión de todo el proceso.

- El sistema sería independiente y complementario a Excel, no se integraría con SICEU y el archivo físico se mantiene.
- El sistema no genera el PDF de la constancia: resguarda la información para emitirla de forma manual, porque el formato y las autoridades cambian.

**Estado actual del entendimiento.**

- Primera ronda: 75 preguntas — 23 respondidas, 22 parciales y 30 pendientes; las 52 parciales o pendientes quedaron cerradas el 11/12/2026 y no se reabren formalmente.
- Segunda ronda: 18 preguntas — 16 completas (incluye reclasificadas), 2 incompletas solo por entrega pendiente de archivos y 0 sin respuesta.
- Queda abierto el tipo de despliegue (nube frente a operación sin conexión), quién paga el alojamiento y quién da soporte.
- Quedan pendientes de archivo un modelo real de constancia y dos o tres archivos de Excel.

---

## 2. Contexto institucional

- SICEU cubre solo la inscripción del estudiante y la emisión de la planilla.
- La pasantía no se carga en SICEU y no puede haber unión entre SICEU y el posible sistema (A7 y pregunta 64).
- En Turén solo el área académica tiene acceso a SICEU y solo aparecen docentes activos de pregrado.
- SICEU no gestiona ni controla tutores, empresas, proyectos, seguimiento, histórico de periodos ni constancias.
- El sistema no reemplaza a Excel: funciona como complemento o sistema independiente (A7 y C3).
- El archivo físico se mantiene junto con la planilla de Excel.
- Los informes suelen contener información de la institución y se entregan en CD: uno queda en biblioteca y otro en el departamento (D10).
- Suele ser información abierta al público o a algún ente, ya que los pasantes no acceden a información tan confidencial (D10).
- No se ha tratado de resolver el problema por ningún medio: siempre se hace de manera tradicional (F3).
- La pérdida de información más grave registrada es cuando se dañan los equipos (F4).

---

## 3. Alcance definido

### Qué hará (decidido)

- Registrar las tutorías de pasantía por periodo, con foco en los docentes.
- Registrar cada caso una sola vez: estudiante, carrera, empresa, periodo, título del informe y los tres tutores.
- Indicar cuál de los tres tutores es el académico, cuál el metodológico y cuál el institucional.
- Buscar por cédula del docente y mostrar en un cuadro todos los periodos acumulados de una vez.
- No distinguir en esa búsqueda si el docente fue tutor académico, metodológico o institucional (Falta 8).
- Resguardar la información necesaria para emitir la constancia de forma manual.
- Migrar el histórico de periodos pasados desde Excel, según los respaldos recuperables y la reincorporación de personal.
- Incluir enfermería, distinguiendo pasantías hospitalarias y comunitarias (Falta 10; corrige la exclusión registrada en la primera ronda).
- Cubrir los tres tipos de tutoría docente: académico, metodológico e institucional (Falta 7).
- Respaldar la información para no depender de un solo equipo.

### Qué NO hará (decidido)

- No inscribir estudiantes ni gestionar todo el proceso de la pasantía (C1).
- No integrarse con SICEU ni cargar la pasantía en ese sistema.
- No reemplazar a Excel; el archivo físico se mantiene.
- No gestionar el proceso completo del estudiante: ni capítulos, ni horas, ni asistencia, ni evaluaciones.
- No dar acceso a estudiantes, docentes ni empresas: solo lo usaría el área.
- No generar el PDF de la constancia desde el sistema (Falta 6 y C5).
- No usar firma digital ni código QR: la constancia se firma y se sella a mano (D8 y C5).
- No emitir constancias para estudiantes (Falta 7).
- No incluir las cartas de culminación ni la carta de postulación: quedan fuera del sistema (Falta 11).

---

## 4. Datos que se registrarían

### Del estudiante

- Cédula.
- Nombres.
- Apellidos.
- Carrera (incluida en el alcance del mensaje de WhatsApp; G3 de la primera ronda solo menciona cédula, nombres y apellidos: **pendiente de confirmación**).

### Del docente

- Cédula.
- Nombres.
- Apellidos.

### Del caso

- Título del informe aprobado — pendiente de confirmación: C2 lo señala como dato faltante.
- Tutor académico, tutor metodológico y tutor institucional, con su rol indicado.
- Periodo académico en que fue tutor.
- Fecha.
- Empresa.

### De la empresa

- Nombre.
- RIF (Registro de Identificación Fiscal).
- Dirección.

Notas sobre los datos:

- C2 (19/12/2026) marcó como datos faltantes el título del informe de pasantía y, de la empresa, el RIF, el nombre y la dirección.
- La Falta 5 completó los tres datos de la empresa: RIF, nombre y dirección.
- El título del informe de pasantía no fue completado en la segunda ronda y queda pendiente de confirmación.
- De forma general, las fuentes señalan que se manejan nombre, cédula, dónde trabaja o labora y título (pregunta 70).

---

## 5. Usuarios y responsabilidades

- Unas 3 personas usarían el sistema (Falta 3, C4 y pregunta 65).
- Coordinador académico.
- Responsable de pasantías.
- Personal de apoyo administrativo.
- La carga de los casos la hace el responsable de área o el coordinador de pasantías (Falta 1).
- Los tutores los asignan el responsable de pasantías y el coordinador de carrera (Falta 2).
- En Turén, solo el área académica tiene acceso al sistema de inscripción (A7 y G3).
- La constancia la solicita el docente.
- Se pide al jefe o responsable de pasantías.
- La redacta el responsable de pasantía.
- La firma el responsable del área (D1/D2 y pregunta 32).
- Va con sello húmedo.
- La administración la haría quien esté en su momento como responsable del área (pregunta 67).
- No se definió quién tiene la última palabra ni qué otras áreas consumen la información (A9, cerrada).
- No se definió quién da soporte ni quién paga el alojamiento (pregunta 67, cerrada; **abierto**).

---

## 6. Flujo operativo actualizado

1. El estudiante se inscribe en SICEU y emite la planilla; la pasantía no se carga en SICEU.
2. El área registra el caso en el sistema: estudiante, carrera, empresa, periodo, título del informe y los tres tutores (académico, metodológico e institucional), indicando el rol de cada uno.
3. Los tutores son asignados por el responsable de pasantías y el coordinador de carrera (Falta 2).
4. Al cerrar el periodo, se busca al docente por su cédula; el sistema muestra todos los periodos acumulados de una vez, sin distinguir si fue tutor académico, metodológico o institucional.
5. El sistema resguarda la información; **no genera el PDF de la constancia**, porque el formato y las autoridades cambian (Falta 6).
6. La constancia se arma manualmente, se imprime, se firma y se sella con sello húmedo.

**Corrección al flujo del mensaje original:** el paso 5 del `entendimiento_pasantias_whatsapp.txt` («Se genera la constancia en PDF») queda corregido por la Falta 6 y por C5: el sistema resguarda la información y la constancia se arma de forma manual.

---

## 7. Constancias

### Tipos y uso

- La del departamento a la empresa, al culminar la pasantía, según el mensaje de WhatsApp.
- La del departamento al tutor académico, sobre todo para su ascenso: es la prioridad (C6).
- La del tutor institucional, que casi no se solicita (D6).
- No hay constancias para estudiantes (Falta 7).
- El sistema cubre los tres tipos de tutoría docente: académico, metodológico e institucional (Falta 7).

### Forma de emisión

- La solicita el docente.
- Se pide al jefe o responsable de pasantías.
- La redacta el responsable de pasantía.
- La firma el responsable del área.
- Va con sello húmedo.
- Cuando una constancia tiene un error, se guarda la original y se emite nuevamente sin correcciones (D9).
- El sistema resguarda la información; la constancia se arma manualmente (Falta 6).

### Firma, sello y verificación

- No lleva firma digital: muy poco se usa.
- No tiene verificación por código QR.
- Lleva sello húmedo (D8 y C5).
- No lleva numeración ni folio (D3).

### Qué queda fuera

- Las cartas de culminación (Falta 11).
- La carta de postulación (Falta 11).
- Las constancias para estudiantes (Falta 7).
- La generación del PDF desde el sistema (Falta 6).

### A reconciliar (abierto)

- El mensaje de WhatsApp enumeraba tres constancias: a la empresa, al tutor académico y la del tutor institucional.
- La Falta 7 responde que no hay constancias para estudiantes y que el sistema cubre los tres tipos de tutoría docente.
- Conviene confirmar si la constancia a la empresa queda dentro y cuáles son esos tres tipos.

---

## 8. Histórico y migración desde Excel

- Hay que migrar información de periodos pasados desde Excel (E2/E6 y C7).
- Los archivos están en los equipos de la universidad (Falta 9).
- La migración depende de que existan respaldos recuperables (E2/E6 y Falta 9).
- También depende de la reincorporación de personal para sacar los archivos de las PC de la universidad (Falta 9).
- Si no aparece la información de un docente, mayormente se deja pendiente porque no tienen el respaldo (Falta 4).
- El error más grave registrado es cuando se dañan los equipos (F4).
- Existen variados archivos Excel, pero no se indicó cuántos hay, desde qué año ni quién los custodia (E2, cerrada).
- No se recibieron aún dos o tres versiones reales de los Excel (E3, cerrada; Falta 9).
- Hay periodos de 5 o 6 estudiantes; para el periodo I-2027 se proyectan unos 100 estudiantes (E1).
- **Pendiente de archivo:** recibir 2 o 3 archivos Excel de periodos distintos para estimar el esfuerzo exacto de carga (Falta 9).

---

## 9. Cobertura del levantamiento

### Cobertura por ronda

| Ronda | Preguntas | Respondidas / completas | Parciales / incompletas | Pendientes / sin respuesta | Cierre |
|---|---:|---|---|---|---|
| Primera | 75 | 23 respondidas | 22 parciales | 30 pendientes | 52 (parciales y pendientes) cerradas el 11/12/2026 |
| Segunda | 18 | 16 completas (incluye reclasificadas) | 2 incompletas, solo por entrega pendiente de archivos | 0 sin respuesta | Sin cierre adicional; no reabre la primera ronda |

### Resumen de las 18 respuestas de la segunda ronda

| # | Pregunta | Clasificación | Respuesta breve |
|---:|---|---|---|
| C1 | Alcance: consultar y emitir constancias frente a todo el proceso | Completada | El enfoque es el registro de tutorías para docentes; no hay inscripción de estudiantes ni gestión de todo el proceso. |
| C2 | Datos básicos | Completada | Faltan el título del informe de pasantía y, de la empresa, el RIF, el nombre y la dirección. |
| C3 | Excel y archivo físico | Reclasificada | El sistema no reemplaza a Excel: es complemento o independiente; ya estaba en A7 y en D10. |
| C4 | Usuarios del sistema | Reclasificada | Unas 3 personas: coordinador académico, pasantías y apoyo administrativo; ya estaba en A9 y en Falta 3. |
| C5 | Constancia en PDF y firma o sello a mano | Reclasificada | Sello húmedo y casi nada de firma digital; no se genera el PDF; ya estaba en D8 y en Falta 6. |
| C6 | Prioridad de la constancia del tutor académico | Reclasificada | Prioridad de las constancias de tutoría para docentes, sobre todo la del tutor académico para ascenso, sin revisar carpeta por carpeta; ya estaba en A2, D6 y F7. |
| C7 | Histórico desde Excel | Reclasificada | Migrar periodos pasados desde Excel; los archivos están en equipos de la universidad; ya estaba en E2/E6 y en Falta 9. |
| F1 | Quién carga los casos | Completada | El responsable de área o el coordinador de pasantías. |
| F2 | Cómo se asignan los tutores | Completada | Mediante el responsable de pasantías y el coordinador de carrera. |
| F3 | Cuántas personas usarían el sistema | Completada | Aproximadamente 3: coordinador académico, pasantías y apoyo administrativo. |
| F4 | Si no aparece la información de un docente | Completada | Mayormente se deja pendiente porque no tienen el respaldo. |
| F5 | Datos de la empresa | Completada | RIF, nombre y dirección. |
| F6 | PDF para imprimir o copiar y pegar | Completada | No se genera el PDF desde el sistema; se resguarda la información y la constancia se arma manualmente. |
| F7 | Constancia real y cuáles generar | Reclasificada en alcance (incompleta por archivo) | No hay constancias para estudiantes y el sistema cubre los tres tipos de tutoría docente; falta el documento de muestra. |
| F8 | Búsqueda por cédula | Completada | Mostrar todos los periodos acumulados de una vez, sin distinguir si fue tutor académico, metodológico o institucional. |
| F9 | Archivos Excel | Reclasificada en criterio (incompleta por archivo) | Migrar según respaldos recuperables y reincorporación de personal; faltan los archivos reales para estimar el esfuerzo. |
| F10 | Enfermería | Completada | Sí se incluye, distinguiendo pasantías hospitalarias y comunitarias. |
| F11 | Cartas de culminación y de postulación | Completada | Quedan fuera del sistema. |

Nota: las 16 respuestas «completas» incluyen las cinco confirmaciones reclasificadas como completas (C3 a C7) y 11 respuestas marcadas “Completada”; F7 y F9 están reclasificadas en criterio/alcance pero se cuentan como incompletas por entrega pendiente de archivos. Ninguna pregunta de la segunda ronda quedó sin respuesta.

### Preguntas de la primera ronda cubiertas por cruce con la segunda

| Pregunta | Ref. | Tema | Origen | Tipo de cobertura |
|---:|---|---|---|---|
| 5 | A5 | Alcance por carrera | Falta 10 | Corrección: enfermería sí se incluye |
| 6 | A6 | Modalidades de pasantía | Falta 10 | Confirmada: hospitalarias y comunitarias |
| 7 | A7 | Excel y SICEU | C3 | Reclasificada (ya estaba respondida) |
| 11 | A9 | Involucrados clave | C4, Falta 3 | Reclasificada |
| 16 | B5 | Registro de empresas | C2, Falta 5 | Completada: RIF, nombre y dirección |
| 17 | B6 | Asignación de tutores | Falta 2 | Completada |
| 31 | D1/D2 | Constancia hacia la empresa y campos | C2, Falta 6, Falta 7 | Completada en criterio; muestra pendiente |
| 36 | D6 | Constancia del tutor académico | C6, Falta 8 | Reclasificada y ampliada |
| 37 | D7 | Constancia por periodo o acumulada | Falta 8 | Completada: todos los periodos acumulados |
| 38 | D8 | Firma, sello y formato del PDF | C5, Falta 6 | Reclasificada; sin generación de PDF |
| 40 | D10 | Resguardo de informes | C3 | Reclasificada (ya estaba respondida) |
| 42 | E2/E6 | Cantidad y custodia de Excel | C7, Falta 9 | Completada en criterio; archivos pendientes |
| 43 | E3 | Versiones de los Excel | Falta 9 | Sin cambio de estado; archivos pendientes |
| 46 | E6 | Histórico a migrar | C7, Falta 9 | Completada en criterio |
| 54 | F7 | Función prioritaria | C6 | Reclasificada (ya estaba respondida) |
| 58 | G3 | Roles y accesos | C4 | Reclasificada (ya estaba respondida) |
| 65 | H1 | Usuarios y accesos | Falta 3 | Completada en criterio: unas 3 personas |

Nota: la segunda ronda no reabre formalmente las 52 preguntas cerradas el 11/12/2026. Solo registra cuáles quedan cubiertas por cruce de respuestas y conserva los estados originales para mantener la trazabilidad.

---

## 10. Hallazgos, tensiones y decisiones abiertas

### Hallazgos

- El problema que origina el pedido es la emisión de constancias de tutoría: hoy obliga a revisar documento por documento para reconstruir los trabajos en los que un docente fue tutor.
- La función prioritaria es consultar por cédula del docente y obtener un consolidado en cuadro, sin revisar carpeta por carpeta.
- La salida en PDF para copiar y pegar se planteó en la primera ronda; la segunda ronda precisó que el sistema no genera el PDF de la constancia.
- El sistema sería independiente y complementario a Excel; no reemplaza la planilla y no se integraría con SICEU.
- Cubre todas las carreras de la universidad; enfermería sí se incluye, con distinción entre pasantías hospitalarias y comunitarias.
- Se reduce el alcance a datos básicos de ejecución, no al proceso completo del estudiante.
- La consulta por cédula debe mostrar todos los periodos acumulados de una vez, sin distinguir el rol del tutor.
- Asignar tutores toma aproximadamente media mañana hablando con coordinadores de carrera (F1/F2).
- Las cartas de culminación se devuelven hasta por un acento, aunque quedan fuera del sistema (F1/F2 y Falta 11).

### Tensiones por reconciliar

- El mensaje enumeraba tres constancias (a la empresa, al tutor académico y la del tutor institucional), mientras la Falta 7 indica que no hay constancias para estudiantes y que el sistema cubre los tres tipos de tutoría docente.
- C2 marcó como faltantes el título del informe y los datos de la empresa; la Falta 5 completó los datos de la empresa, pero el título del informe sigue sin confirmación.
- El sistema no reemplaza a Excel y, a la vez, debe migrar el histórico que hoy está en Excel; la convivencia práctica queda por precisar.
- No hay numeración ni folio de constancias y no se detalló un mecanismo de control de duplicados (D3 y D4, cerrada).
- La primera ronda registró una preferencia por sistema en la nube y por operar sin conexión; la segunda ronda no abordó el punto y la decisión sigue abierta.

### Decisiones abiertas

- Nube frente a operación sin conexión: el tema se omitió del mensaje de WhatsApp por decisión del equipo y no se resolvió en la segunda ronda; no debe presentarse como resuelto.
- Quién paga el alojamiento, con unos 100 estudiantes proyectados para el periodo I-2027.
- Quién da soporte al sistema.
- Si la constancia a la empresa queda dentro y cuáles son los tres tipos de tutoría docente.
- El título del informe de pasantía, señalado como dato faltante en C2.
- Quién valida que la migración quedó correcta (E7, cerrada).
- Frecuencia de respaldo, disponibilidad y tiempos de recuperación (pregunta 68, cerrada).

### Pendiente de archivo

- Adjuntar un modelo real de constancia ya emitida, para respetar campos y redacción (Falta 7).
- Recibir 2 o 3 archivos Excel de periodos distintos para estimar la carga del histórico (Falta 9).

---

## 11. Criterios de aceptación y condiciones previas antes de construir

### Criterios de aceptación registrados

- Que guarde la información del tutor académico, metodológico e institucional (pregunta 75); la modalidad de despliegue (nube frente a operación sin conexión) queda sujeta a la decisión abierta.
- La búsqueda por cédula del docente debe mostrar todos los periodos acumulados de una vez, sin distinguir el rol del tutor (Falta 8).
- La consulta debe mostrar en un cuadro nombre del estudiante, cédula, título del informe y periodo académico en que fue tutor (G3 y pregunta 62); el título del informe quedó marcado como dato faltante en C2.
- El sistema resguarda la información; la constancia se emite manualmente, sin generación de PDF desde el sistema (Falta 6).
- Debe incluir a enfermería con pasantías hospitalarias y comunitarias (Falta 10).
- Debe cubrir los tres tipos de tutoría docente y no emitir constancias para estudiantes (Falta 7).
- No debe integrarse con SICEU ni reemplazar a Excel.
- Las cartas de culminación y de postulación quedan fuera (Falta 11).

### Condiciones previas antes de construir

- Adjuntar un modelo real de constancia (Falta 7; **pendiente de archivo**).
- Recibir 2 o 3 archivos Excel de periodos distintos para estimar el esfuerzo de carga (Falta 9; **pendiente de archivo**).
- Confirmar el título del informe de pasantía, marcado como dato faltante en C2 (**pendiente de confirmación**).
- Resolver nube frente a operación sin conexión (**abierto**).
- Definir quién paga el alojamiento y quién da soporte (**abierto**).
- Confirmar si la constancia a la empresa queda dentro y cuáles son los tres tipos de tutoría docente (**abierto**).
- Revisar qué queda respaldado y qué es recuperable antes de estimar la migración (pregunta 68, cerrada; condición señalada en E2/E6 y Falta 9).

---

## 12. Anexo de trazabilidad

- 10/12/2026, 08:17:04 -04:00: creación del cuestionario original de preguntas.
- 11/12/2026, 00:06:48 -04:00: incorporación de las respuestas de la Prof. Ana Ehresmann.
- 11/12/2026, 00:16:10 -04:00: consolidación del documento Markdown.
- 11/12/2026, 01:09:33 -04:00: cierre de las 52 preguntas en estado PARCIAL o PENDIENTE.
- 19/12/2026: recepción de las respuestas de la segunda ronda (18 preguntas: 16 completas, 2 incompletas por entrega de archivos, 0 sin respuesta).
- 19/12/2026, 21:47:50 -04:00: integración de las 18 respuestas de la segunda ronda y su clasificación en el documento fuente.
- Zona horaria de todas las marcas: UTC-04:00 (hora estándar de Venezuela).

---

El informe queda listo para definir el alcance técnico del sistema.
