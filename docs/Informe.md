# Informe final de levantamiento de información — Sistema de pasantías

**Fecha de emisión:** 19/12/2026

**Última actualización:** 20/12/2026 14:56:49 -04:00.

**Zona horaria:** UTC-04:00 (hora estándar de Venezuela).

**Propósito:** registrar lo relevado y lo confirmado para servir de base al alcance del sistema de pasantías.

## Documentos fuente

- `Levantamiento.md` — cuestionario de 75 preguntas, respuestas de la Prof. Ana Ehresmann y segunda ronda de confirmación integrada el 19/12/2026.
- Segunda ronda de confirmación del entendimiento (19/12/2026): 18 respuestas de la Prof. Ana Ehresmann, integradas en `Levantamiento.md`.
- Tercera ronda de cierre de confirmaciones rápidas (19/12/2026 22:45:14 -04:00): cinco respuestas de la Prof. Ana Ehresmann (RC-8 a RC-12), integradas en `Levantamiento.md`.

Nota: este informe no incorpora datos de otras fuentes. Las cifras y los estados proceden del documento fuente y de las rondas integradas en él. Todo punto se presenta como **decidido**, **pendiente de archivo** o **abierto**, sin presentar como cerrado lo que no lo está. Las referencias RC-1 a RC-12 y RA-1 a RA-11 corresponden a las rondas de confirmación; las referencias A1 a H11 y la numeración 1 a 75, a la primera.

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
- El sistema no genera el PDF de la constancia: resguarda la información para que el departamento la emita de forma manual, porque el formato y las autoridades cambian (RC-10).
- El alcance queda limitado al **núcleo de Turén**, todas las carreras de ese núcleo, incluida enfermería (RC-12).
- La carrera del estudiante y el título del informe aprobado quedaron confirmados como datos a registrar (RC-8 y RC-9).
- El sistema **no emite constancias**: las emite el departamento de forma manual (RC-10).
- La última palabra quedó fuera de alcance por decisión del equipo (RC-11).

**Estado actual del entendimiento.**

- Primera ronda: 75 preguntas — 23 respondidas, 22 parciales y 30 pendientes; las 52 parciales o pendientes quedaron cerradas el 11/12/2026 y no se reabren formalmente.
- Segunda ronda: 18 preguntas — 16 completas (incluye reclasificadas), 2 incompletas solo por entrega pendiente de archivos y 0 sin respuesta.
- Tercera ronda: 5 respuestas (RC-8 a RC-12) — 4 decisiones y 1 tema omitido por decisión del equipo.
- Queda abierto el tipo de despliegue (nube frente a operación sin conexión), quién paga el alojamiento y quién da soporte.
- Quedan pendientes de archivo un modelo real de constancia (RA-7) y dos o tres archivos de Excel (RA-9).
- E7 (quién valida la migración) quedó sin respuesta y CERRADA en la primera ronda; no se infiere responsable ni se reabre en esta revisión.
- RNF-09 no especifica tiempos de respuesta ni concurrencia. RNF-10 no especifica frecuencia de respaldo, recuperación, contraseñas, auditoría ni disponibilidad.

---

## 2. Contexto institucional

- SICEU cubre solo la inscripción del estudiante y la emisión de la planilla.
- La pasantía no se carga en SICEU y no puede haber unión entre SICEU y el posible sistema (A7 y pregunta 64).
- En Turén solo el área académica tiene acceso a SICEU y solo aparecen docentes activos de pregrado.
- SICEU no gestiona ni controla tutores, empresas, proyectos, seguimiento, histórico de periodos ni constancias.
- El sistema no reemplaza a Excel: funciona como complemento o sistema independiente (A7 y RC-3).
- El archivo físico se mantiene junto con la planilla de Excel.
- Los informes suelen contener información de la institución y se entregan en CD: uno queda en biblioteca y otro en el departamento (D10).
- Suele ser información abierta al público o a algún ente, ya que los pasantes no acceden a información tan confidencial (D10).
- No se ha tratado de resolver el problema por ningún medio: siempre se hace de manera tradicional (F3).
- La pérdida de información más grave registrada es cuando se dañan los equipos (F4).
- El registro y la consulta corresponden solo al núcleo de Turén, todas sus carreras, incluida enfermería (RC-12).

---

## 3. Alcance definido

### Qué hará (decidido)

- Registrar las tutorías de pasantía por periodo, con foco en los docentes.
- Registrar cada caso una sola vez: estudiante, carrera, empresa, periodo, título del informe y los tres tutores.
- Indicar cuál de los tres tutores es el académico, cuál el metodológico y cuál el institucional.
- Buscar por cédula del docente y mostrar en un cuadro todos los periodos acumulados de una vez.
- No distinguir en esa búsqueda si el docente fue tutor académico, metodológico o institucional (RA-8).
- Resguardar la información para que el departamento emita la constancia de forma manual (RC-10).
- Migrar el histórico de periodos pasados desde Excel, según los respaldos recuperables y la reincorporación de personal.
- Incluir enfermería, distinguiendo pasantías hospitalarias y comunitarias (RA-10; corrige la exclusión registrada en la primera ronda).
- Registrar los tres tipos de tutoría docente como datos del caso: académico, metodológico e institucional (RA-7 y RC-10).
- Cubrir solo el núcleo de Turén, todas sus carreras, incluida enfermería (RC-12).
- Respaldar la información para no depender de un solo equipo.

### Qué NO hará (decidido)

- No inscribir estudiantes ni gestionar todo el proceso de la pasantía (RC-1).
- No integrarse con SICEU ni cargar la pasantía en ese sistema.
- No reemplazar a Excel; el archivo físico se mantiene.
- No gestionar el proceso completo del estudiante: ni capítulos, ni horas, ni asistencia, ni evaluaciones.
- No dar acceso a estudiantes, docentes ni empresas: solo lo usaría el área.
- No generar el PDF de la constancia desde el sistema (RA-6 y RC-5).
- No usar firma digital ni código QR: la constancia se firma y se sella a mano (D8 y RC-5).
- No emitir constancias para estudiantes (RA-7).
- No emite constancias: las emite el departamento de forma manual; el sistema tampoco genera el PDF (RC-10).
- No incluir las cartas de culminación ni la carta de postulación: quedan fuera del sistema (RA-11).

---

## 4. Datos que se registrarían

### Del estudiante

- Cédula.
- Nombres.
- Apellidos.
- Carrera: **Decidido (RC-8)**. Sí se incluye como dato del estudiante.

### Del docente

- Cédula.
- Nombres.
- Apellidos.

### Del caso

- Título del informe aprobado: **Decidido (RC-9)**. Sí se guarda como dato del caso.
- Tutor académico, tutor metodológico y tutor institucional, con su rol indicado.
- Periodo académico en que fue tutor.
- Fecha.
- Empresa.

### De la empresa

- Nombre.
- RIF (Registro de Identificación Fiscal).
- Dirección.

Notas sobre los datos:

- RC-2 (19/12/2026) marcó como datos faltantes el título del informe de pasantía y, de la empresa, el RIF, el nombre y la dirección.
- La RA-5 completó los tres datos de la empresa: RIF, nombre y dirección.
- El título del informe de pasantía fue confirmado en la tercera ronda como dato del caso (RC-9).
- La carrera del estudiante fue confirmada en la tercera ronda como dato del estudiante (RC-8).
- De forma general, las fuentes señalan que se manejan nombre, cédula, dónde trabaja o labora y título (pregunta 70).

---

## 5. Usuarios y responsabilidades

- Unas 3 personas usarían el sistema (RA-3, RC-4 y pregunta 65).
- Coordinador académico.
- Responsable de pasantías.
- Personal de apoyo administrativo.
- La carga de los casos la hace el responsable de área o el coordinador de pasantías (RA-1).
- Los tutores los asignan el responsable de pasantías y el coordinador de carrera (RA-2).
- En Turén, solo el área académica tiene acceso al sistema de inscripción (A7 y G3).
- La constancia la solicita el docente.
- Se pide al jefe o responsable de pasantías.
- La redacta el responsable de pasantía.
- La firma el responsable del área (D1/D2 y pregunta 32).
- Va con sello húmedo.
- La administración la haría quien esté en su momento como responsable del área (pregunta 67).
- La última palabra quedó fuera de alcance por decisión del equipo (RC-11); no se incorpora. No se definió qué otras áreas consumen la información (A9, cerrada).
- No se definió quién da soporte ni quién paga el alojamiento; ambos asuntos siguen abiertos aunque la pregunta original se conserve como cerrada.

---

## 6. Flujo operativo actualizado

1. El estudiante se inscribe en SICEU y emite la planilla; la pasantía no se carga en SICEU.
2. El área registra el caso en el sistema: estudiante, carrera, empresa, periodo, título del informe y los tres tutores (académico, metodológico e institucional), indicando el rol de cada uno.
3. Los tutores son asignados por el responsable de pasantías y el coordinador de carrera (RA-2).
4. Al cerrar el periodo, se busca al docente por su cédula; el sistema muestra todos los periodos acumulados de una vez, sin distinguir si fue tutor académico, metodológico o institucional.
5. El sistema resguarda la información; **no genera el PDF de la constancia**, porque el formato y las autoridades cambian (RA-6).
6. El departamento arma y emite la constancia manualmente: se imprime, se firma y se sella con sello húmedo (RC-10).

**Corrección al flujo planteado inicialmente:** el paso 5 del planteamiento inicial («Se genera la constancia en PDF») queda corregido por la RA-6, por RC-5 y por RC-10: el sistema resguarda la información, no emite constancia alguna y el departamento la arma de forma manual.

---

## 7. Constancias

### Tipos y uso

- El departamento emite constancias a la empresa, al tutor académico y al tutor institucional (RC-10).
- La constancia al tutor académico, sobre todo para su ascenso, es la prioridad (RC-6).
- La del tutor institucional casi no se solicita (D6).
- No hay constancias para estudiantes (RA-7).
- El sistema no emite ninguna constancia: solo registra los tres tipos de tutoría docente —académico, metodológico e institucional— como datos del caso (RA-7 y RC-10).

### Forma de emisión

- La solicita el docente.
- Se pide al jefe o responsable de pasantías.
- La redacta el responsable de pasantía.
- La firma el responsable del área.
- Va con sello húmedo.
- Cuando una constancia tiene un error, se guarda la original y se emite nuevamente sin correcciones (D9).
- El sistema resguarda la información; el departamento arma y emite la constancia manualmente (RA-6 y RC-10).

### Firma, sello y verificación

- No lleva firma digital: muy poco se usa.
- No tiene verificación por código QR.
- Lleva sello húmedo (D8 y RC-5).
- No lleva numeración ni folio (D3).

### Qué queda fuera

- Las cartas de culminación (RA-11).
- La carta de postulación (RA-11).
- Las constancias para estudiantes (RA-7).
- La generación del PDF desde el sistema (RA-6).

### Cerrado por RC-10

- El planteamiento inicial enumeraba tres constancias: a la empresa, al tutor académico y la del tutor institucional.
- La RA-7 respondió que no hay constancias para estudiantes y que el sistema cubre los tres tipos de tutoría docente.
- RC-10 cierra la contradicción: el sistema no emite constancia alguna; el departamento emite las constancias de forma manual y los tres tipos de tutoría docente son datos que se registran.

---

## 8. Histórico y migración desde Excel

- Hay que migrar información de periodos pasados desde Excel (E2/E6 y RC-7).
- Los archivos están en los equipos de la universidad (RA-9).
- La migración depende de que existan respaldos recuperables (E2/E6 y RA-9).
- También depende de la reincorporación de personal para sacar los archivos de las PC de la universidad (RA-9).
- Si no aparece la información de un docente, mayormente se deja pendiente porque no tienen el respaldo (RA-4).
- El error más grave registrado es cuando se dañan los equipos (F4).
- Existen variados archivos Excel, pero no se indicó cuántos hay, desde qué año ni quién los custodia (E2, cerrada).
- No se recibieron aún dos o tres versiones reales de los Excel (E3, cerrada; RA-9).
- Hay periodos de 5 o 6 estudiantes; para el periodo I-2027 se proyectan unos 100 estudiantes (E1).
- **Pendiente de archivo:** recibir 2 o 3 archivos Excel de periodos distintos para estimar el esfuerzo exacto de carga (RA-9).

---

## 9. Cobertura del levantamiento

### Cobertura por ronda

| Ronda | Preguntas | Respondidas / completas | Parciales / incompletas | Pendientes / sin respuesta | Cierre |
|---|---:|---|---|---|---|
| Primera | 75 | 23 respondidas | 22 parciales | 30 pendientes | 52 (parciales y pendientes) cerradas el 11/12/2026 |
| Segunda | 18 | 16 completas (incluye reclasificadas) | 2 incompletas, solo por entrega pendiente de archivos | 0 sin respuesta | Sin cierre adicional; no reabre la primera ronda |
| Tercera | 5 respuestas | 4 decisiones (completas) | 0 incompletas | 0 pendientes (1 tema fuera de alcance por decisión del equipo) | Cierre de confirmaciones rápidas, 19/12/2026 22:45:14 -04:00 |

### Resumen de las 5 respuestas de la tercera ronda

| # | Tema | Clasificación | Respuesta breve |
|---:|---|---|---|
| RC-8 | Carrera del estudiante | Decidido | Sí debe incluirse como dato del estudiante; cierra la pendiente de G3 (pregunta 58). |
| RC-9 | Título del informe aprobado | Decidido | Sí se guarda como dato del caso; cierra la pendiente de RC-2. |
| RC-10 | Emisión de constancias | Decidido | El sistema no emite constancias ni genera el PDF; las emite el departamento de forma manual. |
| RC-11 | Última palabra | Fuera de alcance por decisión del equipo | No se incorpora; quien firma es el responsable del área (pregunta 32). |
| RC-12 | Ámbito | Decidido | Solo el núcleo de Turén, todas sus carreras, incluida enfermería. |

### Resumen de las 18 respuestas de la segunda ronda

| # | Pregunta | Clasificación | Respuesta breve |
|---:|---|---|---|
| RC-1 | Alcance: consultar y emitir constancias frente a todo el proceso | Completada | El enfoque es el registro de tutorías para docentes; no hay inscripción de estudiantes ni gestión de todo el proceso. |
| RC-2 | Datos básicos | Completada | Faltan el título del informe de pasantía y, de la empresa, el RIF, el nombre y la dirección. |
| RC-3 | Excel y archivo físico | Reclasificada | El sistema no reemplaza a Excel: es complemento o independiente; ya estaba en A7 y en D10. |
| RC-4 | Usuarios del sistema | Reclasificada | Unas 3 personas: coordinador académico, pasantías y apoyo administrativo; ya estaba en A9 y en RA-3. |
| RC-5 | Constancia en PDF y firma o sello a mano | Reclasificada | Sello húmedo y casi nada de firma digital; no se genera el PDF; ya estaba en D8 y en RA-6. |
| RC-6 | Prioridad de la constancia del tutor académico | Reclasificada | Prioridad de las constancias de tutoría para docentes, sobre todo la del tutor académico para ascenso, sin revisar carpeta por carpeta; ya estaba en A2, D6 y F7. |
| RC-7 | Histórico desde Excel | Reclasificada | Migrar periodos pasados desde Excel; los archivos están en equipos de la universidad; ya estaba en E2/E6 y en RA-9. |
| F1 | Quién carga los casos | Completada | El responsable de área o el coordinador de pasantías. |
| F2 | Cómo se asignan los tutores | Completada | Mediante el responsable de pasantías y el coordinador de carrera. |
| F3 | Cuántas personas usarían el sistema | Completada | Aproximadamente 3: coordinador académico, pasantías y apoyo administrativo. |
| F4 | Si no aparece la información de un docente | Completada | Mayormente se deja pendiente porque no tienen el respaldo. |
| F5 | Datos de la empresa | Completada | RIF, nombre y dirección. |
| F6 | PDF para imprimir o copiar y pegar | Completada | No se genera el PDF desde el sistema; se resguarda la información y la constancia se arma manualmente. |
| F7 | Constancia real y cuáles generar | Reclasificada en alcance (incompleta por archivo) | No hay constancias para estudiantes y el sistema cubre los tres tipos de tutoría docente; RC-10 precisó que son datos registrados y que el sistema no emite constancias; falta el documento de muestra. |
| F8 | Búsqueda por cédula | Completada | Mostrar todos los periodos acumulados de una vez, sin distinguir si fue tutor académico, metodológico o institucional. |
| F9 | Archivos Excel | Reclasificada en criterio (incompleta por archivo) | Migrar según respaldos recuperables y reincorporación de personal; faltan los archivos reales para estimar el esfuerzo. |
| F10 | Enfermería | Completada | Sí se incluye, distinguiendo pasantías hospitalarias y comunitarias. |
| F11 | Cartas de culminación y de postulación | Completada | Quedan fuera del sistema. |

Nota: las 16 respuestas «completas» incluyen las cinco respuestas de confirmación reclasificadas como completas (RC-3 a RC-7) y 11 respuestas marcadas “Completada”; F7 y F9 están reclasificadas en criterio/alcance pero se cuentan como incompletas por entrega pendiente de archivos. Ninguna pregunta de la segunda ronda quedó sin respuesta.

### Preguntas de la primera ronda cubiertas por cruce con la segunda

| Pregunta | Ref. | Tema | Origen | Tipo de cobertura |
|---:|---|---|---|---|
| 5 | A5 | Alcance por carrera | RA-10 | Corrección: enfermería sí se incluye |
| 6 | A6 | Modalidades de pasantía | RA-10 | Confirmada: hospitalarias y comunitarias |
| 7 | A7 | Excel y SICEU | RC-3 | Reclasificada (ya estaba respondida) |
| 11 | A9 | Involucrados clave | RC-4, RA-3 | Reclasificada |
| 16 | B5 | Registro de empresas | RC-2, RA-5 | Completada: RIF, nombre y dirección |
| 17 | B6 | Asignación de tutores | RA-2 | Completada |
| 31 | D1/D2 | Constancia hacia la empresa y campos | RC-2, RA-6, RA-7 | Completada en criterio; muestra pendiente |
| 36 | D6 | Constancia del tutor académico | RC-6, RA-8 | Reclasificada y ampliada |
| 37 | D7 | Constancia por periodo o acumulada | RA-8 | Completada: todos los periodos acumulados |
| 38 | D8 | Firma, sello y formato del PDF | RC-5, RA-6 | Reclasificada; sin generación de PDF |
| 40 | D10 | Resguardo de informes | RC-3 | Reclasificada (ya estaba respondida) |
| 42 | E2/E6 | Cantidad y custodia de Excel | RC-7, RA-9 | Completada en criterio; archivos pendientes |
| 43 | E3 | Versiones de los Excel | RA-9 | Sin cambio de estado; archivos pendientes |
| 46 | E6 | Histórico a migrar | RC-7, RA-9 | Completada en criterio |
| 54 | F7 | Función prioritaria | RC-6 | Reclasificada (ya estaba respondida) |
| 58 | G3 | Roles y accesos | RC-4 | Reclasificada (ya estaba respondida) |
| 65 | H1 | Usuarios y accesos | RA-3 | Completada en criterio: unas 3 personas |

Nota: la segunda ronda no reabre formalmente las 52 preguntas cerradas el 11/12/2026. Solo registra cuáles quedan cubiertas por cruce de respuestas y conserva los estados originales para mantener la trazabilidad.

---

## 10. Hallazgos, tensiones y decisiones abiertas

### Hallazgos

- El problema que origina el pedido es la emisión de constancias de tutoría: hoy obliga a revisar documento por documento para reconstruir los trabajos en los que un docente fue tutor.
- La función prioritaria es consultar por cédula del docente y obtener un consolidado en cuadro, sin revisar carpeta por carpeta.
- La salida en PDF para copiar y pegar se planteó en la primera ronda; la segunda ronda precisó que el sistema no genera el PDF de la constancia.
- El sistema sería independiente y complementario a Excel; no reemplaza la planilla y no se integraría con SICEU.
- Cubre todas las carreras del núcleo de Turén; enfermería sí se incluye, con distinción entre pasantías hospitalarias y comunitarias (RC-12).
- Se reduce el alcance a datos básicos de ejecución, no al proceso completo del estudiante.
- La consulta por cédula debe mostrar todos los periodos acumulados de una vez, sin distinguir el rol del tutor.
- Asignar tutores toma aproximadamente media mañana hablando con coordinadores de carrera (F1/F2).
- Las cartas de culminación se devuelven hasta por un acento, aunque quedan fuera del sistema (F1/F2 y RA-11).

### Tensiones por reconciliar

- **Cerrada por RC-10.** El planteamiento inicial enumeraba tres constancias (a la empresa, al tutor académico y la del tutor institucional), mientras la RA-7 indicaba que no hay constancias para estudiantes y que el sistema cubre los tres tipos de tutoría docente. RC-10 precisó que los tres tipos son datos registrados y que el sistema no emite constancia alguna.
- **Cerrada por RC-9.** RC-2 marcó como faltantes el título del informe y los datos de la empresa; la RA-5 completó los datos de la empresa y RC-9 confirmó el título como dato del caso.
- El sistema no reemplaza a Excel y, a la vez, debe migrar el histórico que hoy está en Excel; la convivencia práctica queda por precisar.
- No hay numeración ni folio de constancias y no se detalló un mecanismo de control de duplicados (D3 y D4, cerrada).
- La primera ronda registró una preferencia por sistema en la nube y por operar sin conexión; la segunda ronda no abordó el punto y la decisión sigue abierta.

### Decisiones abiertas

- Nube frente a operación sin conexión: el tema se omitió del planteamiento inicial por decisión del equipo y no se resolvió en la segunda ronda; no debe presentarse como resuelto.
- Quién paga el alojamiento, con unos 100 estudiantes proyectados para el periodo I-2027.
- Quién da soporte al sistema.
- E7 preguntaba quién valida que la migración quedó correcta: no tuvo respuesta y quedó CERRADA en la primera ronda. No se infiere quién lo hará ni se reabre esa pregunta en esta pasada.
- La frecuencia de respaldo, la disponibilidad y los tiempos de recuperación no se especificaron; la pregunta 68 quedó cerrada y esos vacíos no se completan por inferencia.

### Cerradas o fuera de alcance en la tercera ronda

- Carrera del estudiante: Decidido (RC-8).
- Título del informe aprobado: Decidido (RC-9).
- Emisión de constancias: Decidido (RC-10); el sistema no emite constancia alguna y el departamento las emite de forma manual.
- Última palabra: fuera de alcance por decisión del equipo (RC-11); no se incorpora.
- Ámbito: solo el núcleo de Turén, todas sus carreras, incluida enfermería (RC-12); Decidido.

### Pendiente de archivo

- Adjuntar un modelo real de constancia ya emitida, para respetar campos y redacción (RA-7).
- Recibir 2 o 3 archivos Excel de periodos distintos para estimar la carga del histórico (RA-9).

---

## 11. Criterios de aceptación y condiciones previas antes de construir

### Criterios de aceptación registrados

- Que guarde la información del tutor académico, metodológico e institucional (pregunta 75); la modalidad de despliegue (nube frente a operación sin conexión) queda sujeta a la decisión abierta.
- La búsqueda por cédula del docente debe mostrar todos los periodos acumulados de una vez, sin distinguir el rol del tutor (RA-8).
- La consulta debe mostrar en un cuadro nombre del estudiante, cédula, título del informe y periodo académico en que fue tutor (G3 y pregunta 62); el título del informe quedó confirmado como dato del caso (RC-9).
- El sistema resguarda la información; el departamento emite la constancia manualmente, sin generación de PDF desde el sistema (RA-6 y RC-10).
- Debe incluir a enfermería con pasantías hospitalarias y comunitarias (RA-10).
- Debe registrar los tres tipos de tutoría docente como datos del caso; el sistema no emite constancia alguna (RA-7 y RC-10).
- No debe integrarse con SICEU ni reemplazar a Excel.
- Las cartas de culminación y de postulación quedan fuera (RA-11).

### Condiciones previas antes de construir

- Adjuntar un modelo real de constancia (RA-7; **pendiente de archivo**).
- Recibir 2 o 3 archivos Excel de periodos distintos para estimar el esfuerzo de carga (RA-9; **pendiente de archivo**).
- E7 sigue sin respuesta en el registro original y quedó CERRADA el 11/12/2026; no se reabre para asignar la validación de la migración.
- Carrera, título del informe y ámbito ya quedaron decididos (RC-8, RC-9 y RC-12); la emisión de constancias quedó cerrada por RC-10 y la última palabra fuera de alcance por decisión del equipo (RC-11).
- Resolver nube frente a operación sin conexión (**abierto**).
- Definir quién paga el alojamiento y quién da soporte (**abierto**).
- Revisar qué queda respaldado y qué es recuperable antes de estimar la migración (pregunta 68, cerrada; condición señalada en E2/E6 y RA-9).

---

## 12. Anexo de trazabilidad

- 10/12/2026, 08:17:04 -04:00: creación del cuestionario original de preguntas.
- 11/12/2026, 00:06:48 -04:00: incorporación de las respuestas de la Prof. Ana Ehresmann.
- 11/12/2026, 00:16:10 -04:00: consolidación del documento Markdown.
- 11/12/2026, 01:09:33 -04:00: cierre de las 52 preguntas en estado PARCIAL o PENDIENTE.
- 19/12/2026: recepción de las respuestas de la segunda ronda (18 preguntas: 16 completas, 2 incompletas por entrega de archivos, 0 sin respuesta).
- 19/12/2026, 21:47:50 -04:00: integración de las 18 respuestas de la segunda ronda y su clasificación en el documento fuente.
- 19/12/2026, 22:45:14 -04:00: incorporación de las cinco respuestas de la tercera ronda de cierre de confirmaciones (RC-8 a RC-12) y actualización de este informe.
- Zona horaria de todas las marcas: UTC-04:00 (hora estándar de Venezuela).

---

El informe queda listo para definir el alcance técnico del sistema.
