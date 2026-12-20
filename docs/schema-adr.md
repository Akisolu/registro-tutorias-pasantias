# ADR-002: Diseño y justificación del esquema de base de datos (`schema.sql` v2)

**Estado:** Aceptado como base para implementación (con 4 pendientes explícitos).

**Fecha:** 20/12/2026 (UTC-04:00)

**Documentos relacionados:** `ERS.md`, `stack.md` (ADR-001), `schema.sql` (v2).

## 1. Propósito y principio rector

Este documento registra el **porqué** detrás de cada decisión en `schema.sql` v2. El objetivo es que cualquier persona que abra el archivo `.db` dentro de 10 o 20 años entienda qué es una regla de negocio, qué es un candado documental y qué se dejó flexible de forma deliberada para evitar mantenimiento innecesario en un entorno sin administrador de base de datos (DBA).

## 2. Decisiones clave y su justificación

### 2.1 Identificadores subrogados (`id`) y claves naturales (`UNIQUE`)

* **Decisión:** Las entidades maestras (`carreras`, `estudiantes`, `docentes`, `empresas`) y `casos_pasantia` usan `id INTEGER PRIMARY KEY AUTOINCREMENT`. La tabla de asignación `caso_tutores` usa clave compuesta `(caso_id, rol)`, por ser tabla hija sin entidad propia. Las claves naturales (`cedula`, `rif`, `nombre` de carrera) se protegen con restricciones `UNIQUE`.

* **Por qué:** Unifica el modelo y desacopla las relaciones internas de errores administrativos de tipeo. Si en el futuro hay que corregir un dígito en una cédula o RIF, se actualiza una sola fila en la tabla padre sin propagar cambios ni depender de `ON UPDATE CASCADE`.

* **Integridad referencial:** Se usa `ON DELETE RESTRICT` en todas las relaciones hacia entidades históricas para impedir que un borrado accidental destruya registros de pasantías pasadas.

### 2.2 `cedula` como `TEXT` (y normalización en la app)

* **Decisión:** La cédula es `TEXT` y no un entero. No lleva `CHECK` de formato estricto en SQLite.

* **Por qué:** Una cédula no se usa para operaciones aritméticas; guardarla como número pierde ceros a la izquierda y falla con prefijos (`V`, `E`) o datos sucios provenientes de archivos Excel históricos.

* **Contrato de aplicación:** La normalización a forma canónica (ej. `V12345678`) y el formateo visual (`V-12.345.678`) son responsabilidad de una función única compartida entre el formulario y el importador de Excel.

### 2.3 `rif` sin normalización estricta en esquema

* **Decisión:** `empresas.rif` es `TEXT NOT NULL UNIQUE` sin `CHECK` de formato.

* **Por qué:** El formato administrativo del RIF puede variar en registros históricos o cambiar en el futuro. Un `CHECK` rígido obligaría a relajar el esquema más adelante o bloquearía migraciones legítimas desde Excel. La revisión de duplicados queda a cargo del usuario/aplicación.

### 2.4 `carreras` como tabla catálogo

* **Decisión:** Se extrae `carreras(id, nombre, activa)` con `ON DELETE RESTRICT`.

* **Por qué:**

  * **Renombrar** una carrera en el catálogo no rompe los históricos: el `carrera_id` en `estudiantes` permanece intacto y solo se actualiza el texto visible.

  * **Borrar** una carrera con estudiantes asociados queda bloqueado por `ON DELETE RESTRICT`.

  * Si en el futuro se fusionan carreras, se resuelve agregando trazabilidad en el catálogo sin alterar los casos existentes.

### 2.5 `nucleo` como candado documental

* **Decisión:** `casos_pasantia.nucleo` tiene `DEFAULT 'Turén' CHECK (nucleo = 'Turén')`.

* **Por qué:** Aunque el sistema es exclusivo para el Núcleo de Turén (`RF-21`, `RC-12`), incluir el valor en el propio esquema garantiza que, si alguien abre el `.db` en 15 años sin leer la documentación, el archivo declare por sí mismo a qué sede pertenece y evite mezclas accidentales de bases de datos.

### 2.6 `anio_academico`, `lapso_orden` y `periodo` generado

* **Decisión:** Se almacenan `anio_academico` (`INTEGER`) y `lapso_orden` (`1` o `2`), y `periodo` (`I-2026`, `II-2026`) es una columna generada `STORED`.

* **Por qué:** El texto `'II-2026'` es legible para las personas, pero el orden alfabético no coincide con el cronológico (`'I-2027'` quedaría antes que `'II-2026'`). Separar año y lapso permite indexar y ordenar rangos eficientemente (`idx_casos_lapso`), mientras que la columna generada garantiza que el texto nunca se desincronice del año/lapso.

* **Nota de compatibilidad (Windows 7):** `GENERATED ALWAYS AS (...) STORED` requiere SQLite ≥ 3.31. Si la rama de contingencia usa un SQLite anterior, se sustituye por `periodo TEXT NOT NULL` con un `CHECK` de consistencia.

### 2.7 Convención de fechas: negocio vs. auditoría

* **Decisión:**

  * `fecha_registro`: dato de negocio (`RF-04`), hora local Venezuela, formato ISO-8601 `YYYY-MM-DD`, sin `DEFAULT` (la ingresa el usuario o el importador).

  * `creado_en`: auditoría interna, en UTC (`DEFAULT (datetime('now'))`). La app convierte a `UTC-04:00` al mostrar.

* **Por qué:** Separar explícitamente la fecha del trámite de la fecha técnica de inserción evita confusiones al migrar históricos antiguos o al auditar registros años después. El formato ISO-8601 permite índices B-tree cronológicos (`idx_casos_fecha`).

### 2.8 `modalidad_pasantia` genérica con `'no_aplica'` y `'otro'`

* **Decisión:** En lugar de una columna nombrada `modalidad_enfermeria`, se usa `modalidad_pasantia` con `CHECK (modalidad_pasantia IN ('hospitalaria', 'comunitaria', 'no_aplica', 'otro'))` y una columna `nota_modalidad` obligatoria solo cuando el valor es `'otro'`.

* **Por qué:**

  * Evita acoplar el nombre de una columna a una carrera específica; si mañana otra carrera requiere modalidad, no hace falta renombrar columnas ni crear tablas extra.

  * El valor `'no_aplica'` resuelve la ambigüedad frente a `NULL`: **`NULL`** significa *"pendiente de llenar"*, mientras que **`'no_aplica'`** significa *"verificado que no aplica"* (la UI lo traduce a `"No aplica"`).

### 2.9 `respaldo_completo` en `caso_tutores` (no en `docentes`)

* **Decisión:** `respaldo_completo` y `observacion_respaldo` viven en `caso_tutores`.

* **Por qué:** El respaldo documental depende del caso y del periodo, no es una propiedad eterna del docente. Un profesor puede tener respaldo completo en `I-2026` y pendiente en `II-2026`. Mover el campo a la tabla de asignación refleja fielmente la realidad operativa (`RF-20`, `RN-10`).

### 2.10 `rol` con `CHECK` + `'otro'` y `RN-02` flexible

* **Decisión:** `caso_tutores.rol` usa `CHECK (rol IN ('academico', 'metodologico', 'institucional', 'otro'))` con `rol_nota` obligatoria si es `'otro'`. No se agrega ningún *trigger* que exija exactamente 3 tutores por caso.

* **Por qué:**

  * El `ERS.md` define tres roles fijos (`RF-06`, `RN-02`), por lo que un `CHECK` es más simple y barato que una tabla de catálogo; añadir `'otro'` + `rol_nota` permite extensión futura sin `ALTER TABLE`.

  * En un sistema que probablemente no tenga mantenedor dedicado, un *trigger* rígido de "exactamente 3 tutores" se convierte en un obstáculo si la norma cambia a 2 o 4 roles. La completitud pasa a ser responsabilidad del usuario/UI.

Nota: `PRIMARY KEY (caso_id, rol)` impide dos tutores con `rol='otro'` en el mismo caso. Es una decisión deliberada coherente con «sistema sin mantenedor»: `'otro'` cubre un rol alternativo por caso, no múltiples roles externos simultáneos. Si en el futuro se necesitan varios roles alternativos, se migra a tabla catálogo `roles` (la opción que se discutió en la revisión del esquema).

### 2.11 Vista `v_consulta_docente`

* **Decisión:** La vista consolida todos los periodos acumulados por cédula del docente sin filtrar por rol (`RF-07`, `RF-08`).

* **Por qué:** Incluye columnas adicionales (`carrera_estudiante`, `modalidad_pasantia`, `estado_respaldo`, `anio_academico`, `lapso_orden`) para permitir ordenamiento cronológico y trazabilidad en SQL; la proyección visual a las 4 columnas del cuadro (`RF-09`) se realiza en la interfaz.

## 3. Pendientes explícitos del esquema

1. **Poblar `carreras`:** Falta la lista oficial de nombres de carreras del Núcleo de Turén (incluyendo enfermería).

2. **`UNIQUE (caso_id, docente_id)`:** Se mantiene por defecto en `caso_tutores`, pero está pendiente confirmar con el departamento si un mismo docente puede ocupar dos roles distintos en el mismo caso (p. ej., académico + metodológico).

3. **Versión de SQLite en Windows 7:** Si se activa la rama de contingencia, verificar si SQLite ≥ 3.31 está disponible para decidir entre `periodo` generado `STORED` o `TEXT` + `CHECK`.

4. **Contrato de normalización en Python:** Documentar e implementar la función compartida de normalización de cédulas entre el formulario de carga y el importador de Excel.