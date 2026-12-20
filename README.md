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
- `schema.sql` en la raíz es el esquema autoritativo; `docs/schema.sql` es su copia documental exacta. La tabla `caso_tutores` usa la clave primaria compuesta `(caso_id, rol)` y además aplica `UNIQUE (caso_id, docente_id)`, cuya pertinencia está pendiente de confirmar.
- El esquema es una base física vigente, no una implementación completa de todos los requisitos: RN-02 y otros controles siguen dependiendo de la aplicación o de decisiones pendientes.

## Documentos

- [ERS.md](docs/ERS.md) — especificación de requisitos de software: 21 requisitos funcionales, 10 no funcionales, 10 reglas de negocio, modelo de datos, interfaces y trazabilidad.
- [Informe.md](docs/Informe.md) — informe final del levantamiento: problema, alcance, datos, usuarios, flujo, constancias, cobertura, hallazgos y decisiones.
- [Levantamiento.md](docs/Levantamiento.md) — cuestionario original de 75 preguntas con sus estados, las rondas de confirmación RC-1 a RC-12 y RA-1 a RA-11, y el anexo de uso del cuestionario.
- [stack.md](docs/stack.md) — ADR-001 del stack técnico y de la contingencia Windows 7.
- [schema-adr.md](docs/schema-adr.md) — ADR-002 del esquema SQLite y de sus pendientes físicos.
- [schema.sql](docs/schema.sql) — copia documental del esquema autoritativo en la raíz (`schema.sql`).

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
├── schema.sql
└── stack.md
src/
└── domain/
    └── ports.py
.opencode/
├── agents/
└── opencode.jsonc
README.md
schema.sql
```

La carpeta `.opencode/` se mantiene en la raíz del repositorio porque OpenCode descubre los agentes y la configuración del proyecto desde esa ubicación.

## Uso

Consultar `ERS.md` para los requisitos, `Informe.md` para el entendimiento general y `Levantamiento.md` para el detalle de las preguntas y las respuestas. Las tres fechas de referencia son 10/12/2026, 11/12/2026 y 19/12/2026, en zona horaria UTC-04:00 (hora estándar de Venezuela).
