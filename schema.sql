PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS estudiantes (
    cedula TEXT PRIMARY KEY CHECK (length(trim(cedula)) > 0),
    nombres TEXT NOT NULL CHECK (length(trim(nombres)) > 0),
    apellidos TEXT NOT NULL CHECK (length(trim(apellidos)) > 0),
    carrera TEXT NOT NULL CHECK (length(trim(carrera)) > 0)
);

CREATE TABLE IF NOT EXISTS docentes (
    cedula TEXT PRIMARY KEY CHECK (length(trim(cedula)) > 0),
    nombres TEXT NOT NULL CHECK (length(trim(nombres)) > 0),
    apellidos TEXT NOT NULL CHECK (length(trim(apellidos)) > 0),
    respaldo_completo INTEGER NOT NULL DEFAULT 1 CHECK (respaldo_completo IN (0, 1)),
    observacion_respaldo TEXT
);

CREATE TABLE IF NOT EXISTS empresas (
    rif TEXT PRIMARY KEY CHECK (length(trim(rif)) > 0),
    nombre TEXT NOT NULL CHECK (length(trim(nombre)) > 0),
    direccion TEXT NOT NULL CHECK (length(trim(direccion)) > 0)
);

CREATE TABLE IF NOT EXISTS casos_pasantia (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nucleo TEXT NOT NULL DEFAULT 'Turen' CHECK (nucleo = 'Turen'),
    periodo TEXT NOT NULL CHECK (length(trim(periodo)) > 0),
    fecha_registro TEXT NOT NULL, -- ISO-8601: YYYY-MM-DD
    titulo_informe TEXT NOT NULL CHECK (length(trim(titulo_informe)) > 0),
    modalidad_enfermeria TEXT CHECK (
        modalidad_enfermeria IS NULL
        OR modalidad_enfermeria IN ('hospitalaria', 'comunitaria')
    ),
    cedula_estudiante TEXT NOT NULL REFERENCES estudiantes(cedula) ON RESTRICT DELETE,
    rif_empresa TEXT NOT NULL REFERENCES empresas(rif) ON RESTRICT DELETE,
    creado_en TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (nucleo, periodo, cedula_estudiante)
);

CREATE TABLE IF NOT EXISTS caso_tutores (
    caso_id INTEGER NOT NULL REFERENCES casos_pasantia(id) ON DELETE CASCADE,
    cedula_docente TEXT NOT NULL REFERENCES docentes(cedula) ON RESTRICT DELETE,
    rol TEXT NOT NULL CHECK (rol IN ('academico', 'metodologico', 'institucional')),
    PRIMARY KEY (caso_id, rol),
    UNIQUE (caso_id, cedula_docente)
);

-- Vista consolidada por docente: todos los periodos acumulados sin distinguir rol
CREATE VIEW IF NOT EXISTS v_consulta_docente AS
SELECT
    ct.cedula_docente AS cedula_docente,
    e.nombres || ' ' || e.apellidos AS nombre_estudiante,
    e.cedula AS cedula_estudiante,
    e.carrera AS carrera_estudiante,
    c.titulo_informe AS titulo_informe,
    c.periodo AS periodo,
    c.modalidad_enfermeria AS modalidad_enfermeria,
    CASE
        WHEN d.respaldo_completo = 1 THEN 'Respaldado'
        ELSE 'Pendiente'
    END AS estado_respaldo
FROM caso_tutores ct
JOIN casos_pasantia c ON c.id = ct.caso_id
JOIN estudiantes e ON e.cedula = c.cedula_estudiante
JOIN docentes d ON d.cedula = ct.cedula_docente;

CREATE INDEX IF NOT EXISTS idx_casos_periodo ON casos_pasantia(periodo);
CREATE INDEX IF NOT EXISTS idx_tutores_docente ON caso_tutores(cedula_docente);