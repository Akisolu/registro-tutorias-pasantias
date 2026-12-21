-- ============================================================================
-- Sistema de registro de tutorías de pasantías — Núcleo Turén
-- Esquema base SQLite — Versión 2
-- Requiere: SQLite >= 3.31 (por columna generada STORED en `periodo`).
--   Nota Windows 7: si el entorno destino tiene SQLite < 3.31, sustituir
--   `periodo` por TEXT NOT NULL con CHECK de consistencia contra
--   `anio_academico` y `lapso_orden`.
-- ============================================================================

PRAGMA foreign_keys = ON;
-- Espera acotada ante bloqueos de escritura. Cada conexión de la aplicación
-- fija su propio valor; este PRAGMA documenta el aplicado por el repositorio.
PRAGMA busy_timeout = 5000;

-- ----------------------------------------------------------------------------
-- 1. Catálogo de carreras
-- ----------------------------------------------------------------------------
-- Renombrar una carrera aquí no rompe históricos (los casos referencian `id`).
-- Borrar una carrera con casos asociados está bloqueado por ON DELETE RESTRICT.
-- PENDIENTE: poblar nombres oficiales del Núcleo de Turén (incluye enfermería).
CREATE TABLE IF NOT EXISTS carreras (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE CHECK (length(trim(nombre)) > 0),
    activa INTEGER NOT NULL DEFAULT 1 CHECK (activa IN (0, 1))
);

-- ----------------------------------------------------------------------------
-- 2. Entidades principales (id subrogado + clave natural UNIQUE)
-- ----------------------------------------------------------------------------
-- Contrato de capa de aplicación (NO del esquema):
--   * `cedula` se guarda en forma canónica (ej. 'V12345678') usando una única
--     función de normalización compartida entre el formulario y el importador
--     de Excel. El formateo visual ('V-12.345.678') se hace al mostrar.
CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cedula TEXT NOT NULL UNIQUE CHECK (length(trim(cedula)) > 0),
    nombres TEXT NOT NULL CHECK (length(trim(nombres)) > 0),
    apellidos TEXT NOT NULL CHECK (length(trim(apellidos)) > 0),
    carrera_id INTEGER NOT NULL REFERENCES carreras(id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS docentes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cedula TEXT NOT NULL UNIQUE CHECK (length(trim(cedula)) > 0),
    nombres TEXT NOT NULL CHECK (length(trim(nombres)) > 0),
    apellidos TEXT NOT NULL CHECK (length(trim(apellidos)) > 0)
);

-- Nota: `rif` no se normaliza por CHECK en el esquema para no bloquear cargas
-- históricas ante cambios de formato; deduplicación/revisión queda en app/usuario.
CREATE TABLE IF NOT EXISTS empresas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rif TEXT NOT NULL UNIQUE CHECK (length(trim(rif)) > 0),
    nombre TEXT NOT NULL CHECK (length(trim(nombre)) > 0),
    direccion TEXT NOT NULL CHECK (length(trim(direccion)) > 0)
);

-- ----------------------------------------------------------------------------
-- 3. Casos de pasantía
-- ----------------------------------------------------------------------------
-- Convención de fechas:
--   * `fecha_registro`: dato de negocio (hora local Venezuela), formato ISO-8601
--     'YYYY-MM-DD', sin DEFAULT (la provee el usuario o el importador).
--   * `creado_en`: auditoría interna en UTC ('YYYY-MM-DD HH:MM:SS'). La app
--     convierte a UTC-04:00 al mostrar.
--
-- Modalidad de pasantía:
--   * NULL: pendiente de llenar.
--   * 'no_aplica': explícitamente verificado que no aplica (la UI lo traduce).
--   * 'hospitalaria' | 'comunitaria': casos que lo requieran (p. ej. enfermería).
--   * 'otro': exige `nota_modalidad` no vacía.
CREATE TABLE IF NOT EXISTS casos_pasantia (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nucleo TEXT NOT NULL DEFAULT 'Turén' CHECK (nucleo = 'Turén'),
    anio_academico INTEGER NOT NULL CHECK (anio_academico BETWEEN 1990 AND 2100),
    lapso_orden INTEGER NOT NULL CHECK (lapso_orden IN (1, 2)),
    periodo TEXT GENERATED ALWAYS AS (
        CASE lapso_orden
            WHEN 1 THEN 'I-' || anio_academico
            ELSE 'II-' || anio_academico
        END
    ) STORED,
    fecha_registro TEXT NOT NULL CHECK (
        fecha_registro GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'
    ),
    titulo_informe TEXT NOT NULL CHECK (length(trim(titulo_informe)) > 0),
    modalidad_pasantia TEXT CHECK (
        modalidad_pasantia IS NULL
        OR modalidad_pasantia IN ('hospitalaria', 'comunitaria', 'no_aplica', 'otro')
    ),
    nota_modalidad TEXT,
    estudiante_id INTEGER NOT NULL REFERENCES estudiantes(id) ON DELETE RESTRICT,
    empresa_id INTEGER NOT NULL REFERENCES empresas(id) ON DELETE RESTRICT,
    creado_en TEXT NOT NULL DEFAULT (datetime('now')),
    CHECK (
        modalidad_pasantia IS NULL
        OR modalidad_pasantia != 'otro'
        OR (nota_modalidad IS NOT NULL AND length(trim(nota_modalidad)) > 0)
    ),
    UNIQUE (nucleo, anio_academico, lapso_orden, estudiante_id)
);

-- ----------------------------------------------------------------------------
-- 4. Tutores asignados por caso (RN-02 flexible, sin trigger de completitud)
-- ----------------------------------------------------------------------------
-- La completitud de los 3 tutores (académico, metodológico, institucional) es
-- responsabilidad del departamento/UI, no un candado de esquema.
-- `respaldo_completo` y `observacion_respaldo` viven aquí porque el respaldo
-- depende del caso/periodo, no es una propiedad eterna del docente.
--
-- PENDIENTE: confirmar con el departamento si un docente puede ocupar dos roles
-- distintos en el mismo caso (p. ej. académico + metodológico). Mientras no se
-- confirme, se mantiene UNIQUE (caso_id, docente_id).
CREATE TABLE IF NOT EXISTS caso_tutores (
    caso_id INTEGER NOT NULL REFERENCES casos_pasantia(id) ON DELETE CASCADE,
    docente_id INTEGER NOT NULL REFERENCES docentes(id) ON DELETE RESTRICT,
    rol TEXT NOT NULL CHECK (
        rol IN ('academico', 'metodologico', 'institucional', 'otro')
    ),
    rol_nota TEXT,
    respaldo_completo INTEGER NOT NULL DEFAULT 1 CHECK (respaldo_completo IN (0, 1)),
    observacion_respaldo TEXT,
    PRIMARY KEY (caso_id, rol),
    -- PENDIENTE: confirmar si un docente puede tener dos roles en el mismo caso.
    UNIQUE (caso_id, docente_id),
    -- 'otro' exige nota; el resto la admite opcional.
    -- Nota: PRIMARY KEY (caso_id, rol) impide dos tutores con rol='otro' en
    -- el mismo caso. Si se necesitan varios roles alternativos, migrar a
    -- tabla catálogo `roles` (ver ADR-002 §2.10).
    CHECK (
        rol != 'otro'
        OR (rol_nota IS NOT NULL AND length(trim(rol_nota)) > 0)
    )
);

-- ----------------------------------------------------------------------------
-- 5. Vista consolidada de consulta por docente (RF-07, RF-08, RF-09)
-- ----------------------------------------------------------------------------
-- Devuelve todos los periodos acumulados del docente sin filtrar por rol.
-- Incluye columnas adicionales (`carrera_estudiante`, `modalidad_pasantia`,
-- `estado_respaldo`); la proyección a las 4 columnas del cuadro (RF-09) la
-- realiza la UI.
CREATE VIEW IF NOT EXISTS v_consulta_docente AS
SELECT
    d.cedula AS cedula_docente,
    e.nombres || ' ' || e.apellidos AS nombre_estudiante,
    e.cedula AS cedula_estudiante,
    ca.nombre AS carrera_estudiante,
    c.titulo_informe AS titulo_informe,
    c.periodo AS periodo,
    c.anio_academico AS anio_academico,
    c.lapso_orden AS lapso_orden,
    c.modalidad_pasantia AS modalidad_pasantia,
    CASE
        WHEN ct.respaldo_completo = 1 THEN 'Respaldado'
        ELSE 'Pendiente'
    END AS estado_respaldo
FROM caso_tutores ct
JOIN casos_pasantia c ON c.id = ct.caso_id
JOIN estudiantes e ON e.id = c.estudiante_id
JOIN carreras ca ON ca.id = e.carrera_id
JOIN docentes d ON d.id = ct.docente_id;

-- ----------------------------------------------------------------------------
-- 6. Índices para consulta y filtrado cronológico
-- ----------------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_casos_lapso
    ON casos_pasantia (anio_academico, lapso_orden);

CREATE INDEX IF NOT EXISTS idx_casos_fecha
    ON casos_pasantia (fecha_registro);

CREATE INDEX IF NOT EXISTS idx_casos_estudiante
    ON casos_pasantia (estudiante_id);

CREATE INDEX IF NOT EXISTS idx_tutores_docente
    ON caso_tutores (docente_id);