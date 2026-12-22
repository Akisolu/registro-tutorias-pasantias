# Sistema de registro de tutorías de pasantías

Documentación del levantamiento de información y de los requisitos del sistema para el área de pasantías de la UNEFA, núcleo de Turén.

## Estado actual

- El sistema registra tutorías de pasantía por periodo, con foco en los docentes.
- Permite consultar por cédula del docente y muestra todos los periodos acumulados en un solo cuadro, sin distinguir el rol del tutor.
- Resguarda la información para que el departamento emita las constancias de forma manual; el sistema no emite constancias ni genera el PDF.
- Migra el histórico de periodos pasados desde los Excel, según respaldos recuperables y reincorporación de personal.
- Cubre solo el núcleo de Turén, todas sus carreras, incluida enfermería, con pasantías hospitalarias y comunitarias.
- Lo usarían unas 3 personas: coordinador académico, responsable de pasantías y apoyo administrativo.
- No inscribe estudiantes, no gestiona todo el proceso de la pasantía, no se integra con SICEU y no incluye cartas de culminación ni de postulación.
- `schema.sql` en la raíz es el único esquema físico y autoritativo; no hay copia en `docs/`. La tabla `caso_tutores` usa la clave primaria compuesta `(caso_id, rol)` y además aplica `UNIQUE (caso_id, docente_id)`, cuya pertinencia está pendiente de confirmar.
- El esquema es una base física vigente, no una implementación completa de todos los requisitos: RN-02 y otros controles siguen dependiendo de la aplicación o de decisiones pendientes.

## Aplicación de escritorio

La aplicación implementada está en `src/registro_tutorias_pasantias/` y se abre con:

```
uv run registro-tutorias-pasantias
```

Hoy permite consultar por cédula del docente contra la vista `v_consulta_docente`, eligiendo el prefijo `V`/`E` en un desplegable de solo lectura y escribiendo número y separadores en el campo de cédula; muestra el nombre del docente registrado o indica si no se encontró, además de los periodos acumulados en un cuadro de 4 columnas (estudiante, cédula, título del informe y periodo), con un resumen de registros y pendientes. Si el docente existe pero no tiene registros, lo indica por separado. También ofrece respaldo manual de la base con `SqliteBackupStore`, que nunca sobrescribe un respaldo existente y muestra la ruta final creada. No emite constancias ni genera PDF, y la UI actual todavía no importa Excel (existe el adaptador `OpenpyxlExcelReader`, sin conexión en la ventana).

Configuración:

- `REGISTRO_TUTORIAS_DB`: ruta de la base SQLite; por defecto `datos/registro_tutorias.sqlite3` en la raíz del repo. Se rechaza si está vacía o tiene espacios al inicio o al final.
- `REGISTRO_TUTORIAS_ESQUEMA`: ruta de `schema.sql`; por defecto `schema.sql` en la raíz.
- Si la base no existe, se crea aplicando el esquema. Si ya existe, no se vuelve a aplicar: se valida contra `sqlite_master` que contenga `casos_pasantia`, `caso_tutores` y `v_consulta_docente`, y si falta algo la app falla con error claro. `/datos/` está en `.gitignore`.

### Datos ficticios para probar

`scripts/poblar_demo.py` (con `src/registro_tutorias_pasantias/datos_demo.py`) crea una base con datos ficticios deterministas:

```
uv run python scripts/poblar_demo.py [--db RUTA] [--esquema RUTA] [--sobrescribir]
```

Sin argumentos puebla la misma base por defecto de la app. Nunca reemplaza una base existente sin `--sobrescribir`. El dataset tiene 14 casos, 10 estudiantes, 4 carreras (incluida Enfermería), 4 empresas, años 2023-2025, ambos lapsos, modalidades `hospitalaria`, `comunitaria`, `no_aplica` y `otro`, y respaldos `Respaldado`/`Pendiente` mezclados. Docentes ficticios para consultar:

| Cédula | Docente |
|---|---|
| V-90.000.001 | Ana Ficticia Demo |
| V-90.000.002 | Luis Ejemplo Prueba |
| E-90.000.003 | Elena Muestra Ficticia |
| V-90.000.004 | Carlos Simulado Demo |

### Verificación local

```
uv run ruff check .
uv run ruff format --check .
uv run ty check .
uv run pytest
```

`scripts/verify.ps1` ejecuta la verificación en Windows (por defecto aplica `ruff format .`; con `-CheckFormat` valida sin modificar y con `-GitStatus` muestra el estado de git). La suite tiene 117 pruebas headless (sin ventanas Tk). No hay CI ni pre-commit configurados.

## Documentos

- [ERS.md](docs/ERS.md) — especificación de requisitos de software: 21 requisitos funcionales, 10 no funcionales, 10 reglas de negocio, modelo de datos, interfaces y trazabilidad.
- [Informe.md](docs/Informe.md) — informe final del levantamiento: problema, alcance, datos, usuarios, flujo, constancias, cobertura, hallazgos y decisiones.
- [Levantamiento.md](docs/Levantamiento.md) — cuestionario original de 75 preguntas con sus estados, las rondas de confirmación RC-1 a RC-12 y RA-1 a RA-11, y el anexo de uso del cuestionario.
- [stack.md](docs/stack.md) — ADR-001 del stack técnico y de la contingencia Windows 7.
- [schema-adr.md](docs/schema-adr.md) — ADR-002 del esquema SQLite y de sus pendientes físicos.

## Cobertura del levantamiento

| Ronda | Resultado |
|---|---|
| Primera | 75 preguntas: 23 respondidas, 22 parciales y 30 pendientes; las 52 parciales o pendientes quedaron cerradas el 11/12/2026. |
| Segunda | 18 respuestas: 16 completas, 2 incompletas solo por entrega pendiente de archivos, 0 sin respuesta. |
| Tercera | 5 respuestas (RC-8 a RC-12): 4 decisiones y 1 tema omitido por decisión del equipo. |

## Pendiente y decisiones abiertas

- Adjuntar un modelo real de constancia ya emitida (RA-7).
- Recibir 2 o 3 archivos Excel de periodos distintos para estimar el esfuerzo de carga (RA-9).
- Definir nube frente a operación sin conexión; el tema se omitió del planteamiento inicial por decisión del equipo y sigue abierto.
- Definir quién paga el alojamiento y quién da soporte.
- E7 (quién valida la migración) quedó sin respuesta y CERRADA en la primera ronda; no se infiere responsable ni se reabre en esta revisión.
- RNF-09 no especifica tiempos de respuesta ni concurrencia. RNF-10 no especifica frecuencia de respaldo, recuperación, contraseñas, auditoría ni disponibilidad; quién da soporte sigue abierto.

El esquema no configura WAL. No se debe usar WAL para concurrencia multi-PC sobre SMB o almacenamiento de red; hasta que se decida la topología, no se presupone acceso concurrente entre equipos. La contingencia Windows 7 no está confirmada.

## Estructura documental y componentes citados

```
docs/
├── ERS.md
├── Informe.md
├── Levantamiento.md
├── README.md
├── schema-adr.md
└── stack.md
scripts/
├── poblar_demo.py
└── verify.ps1
src/
├── domain/
│   ├── normalizacion.py
│   └── ports.py
├── infrastructure/
│   ├── backup_store.py
│   ├── excel_reader.py
│   └── sqlite_caso_repository.py
└── registro_tutorias_pasantias/
    ├── __init__.py
    ├── app.py
    ├── composition.py
    ├── config.py
    ├── datos_demo.py
    ├── servicios.py
    └── ui_ventana.py
tests/
├── test_app.py
├── test_backup_store.py
├── test_composition.py
├── test_config.py
├── test_excel_reader.py
├── test_normalizacion.py
├── test_poblar_demo.py
├── test_servicios.py
├── test_sqlite_caso_repository.py
└── test_ui_ventana.py
prototypes/
└── prototype_tkinter.py
.opencode/
├── agents/
└── opencode.jsonc
README.md
schema.sql
```

La carpeta `.opencode/` se mantiene en la raíz del repositorio porque OpenCode descubre los agentes y la configuración del proyecto desde esa ubicación.

## Uso

Consultar `ERS.md` para los requisitos, `Informe.md` para el entendimiento general y `Levantamiento.md` para el detalle de las preguntas y las respuestas. Las tres fechas de referencia son 10/12/2026, 11/12/2026 y 19/12/2026, en zona horaria UTC-04:00 (hora estándar de Venezuela).
