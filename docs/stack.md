# ADR-001: Stack técnico del Sistema de registro de tutorías de pasantías (Núcleo Turén)

**Estado:** Aceptada para la rama principal, con decisiones abiertas del ERS pendientes.

**Fecha:** 20/12/2026 (fecha actual del entorno; no es un requisito del ERS).

**Zona horaria:** UTC-04:00 (hora estándar de Venezuela).

**Documento relacionado:** `ERS.md`.

## 1. Resumen ejecutivo

El principio rector de este ADR es **datos soberanos, capa delgada**: el activo durable es el archivo SQLite y su esquema explícito, no el runtime, el empaquetado ni la interfaz. Como aspiración de diseño, se busca que los datos puedan conservarse y consultarse durante 10–20 años; el reemplazo futuro de la aplicación es una posibilidad, no un plan confirmado ni una garantía.

La aplicación actual es una capa delgada sobre el esquema, las vistas y las reglas de datos. La elección de tecnología se subordina a que el archivo siga conservando su contenido, su estructura y su trazabilidad si la interfaz cambia o si otra aplicación reemplaza a la actual con el tiempo.

El stack aprobado es: **Python + uv + Tkinter/ttk + SQLite + openpyxl en modo `read_only` + ruff/typecheck/pytest + PyInstaller `--onedir`**.

El contexto operativo es conservador: unas **3 personas internas** del área, unos **100 estudiantes proyectados para el periodo I-2027** y hardware modesto: **Windows 10, Intel Celeron ~1 GHz y 4 GB de RAM**. Las decisiones se toman para que arranque, consulta y migración sean viables en ese equipo sin servicio de base de datos ni navegador.

Aclaración importante: **RNF-09 deja el rendimiento sin especificar** (tiempos de respuesta y concurrencia: «No especificado en las fuentes»). Por ello **no se inventan métricas** de respuesta, concurrencia ni consumo: las decisiones se justifican por criterios cualitativos (arranque, huella de memoria, ausencia de servicios) y no por cifras no registradas en el ERS.

## 2. Tabla del stack aprobado

| Componente | Elección | Alternativa descartada | Motivo principal |
|---|---|---|---|
| Lenguaje y entorno | Python 3.14 (`pyproject.toml` fija `>=3.14`; `.python-version` = 3.14); evitar 3.15 sin validar en las máquinas destino | Python 3.15 sin validación previa en el equipo destino | La configuración vigente es 3.14; 3.15 no se adopta sin evidencia en destino (RNF-09, RNF-10). |
| Gestión de dependencias | `uv` | `pip` + `venv`; Poetry | Entorno reproducible y ligero, con menos ceremonia que Poetry en un equipo con pocas personas. |
| Interfaz | Tkinter/ttk; prototipo `prototypes/prototype_tkinter.py`, verificado con `ttk.Treeview`, tema `vista` con *fallback*, fuente Segoe UI con *fallback* y sin emisión de PDF | PyQt/wxPython; Web/Electron | Está en la biblioteca estándar, evita navegador y servidor y ya fue validado en el prototipo (RF-07, RF-08, RF-09, RF-14, RNF-01). |
| Base de datos | SQLite con `schema.sql` explícito, `PRAGMA foreign_keys = ON`, vistas estables y respaldo definido por la aplicación | PostgreSQL/MySQL | Un solo archivo, sin servicio ni administración; el esquema aporta estructura y claves estables, pero no implementa por sí solo todas las reglas RN ni la política operativa de respaldo (RF-01 a RF-06, RF-19, RF-20, RN-01..RN-10, RNF-06). |
| Excel / migración | `openpyxl` con `read_only=True`; sin `pandas` en *runtime* | `pandas` en *runtime* | Lectura por *streaming* con bajo consumo de RAM frente a `pandas`, en un equipo de 4 GB (RF-13); sujeto a RA-9 pendiente. |
| Calidad | `ruff`, `ty` y `pytest`, declarados en el grupo `dev` de `pyproject.toml` | Sin herramientas de calidad o verificación manual | Se ejecutan en desarrollo, no en el equipo destino; detectan errores antes del despliegue sin cargar la máquina del usuario. |
| Validación | `dataclasses` planos y validadores explícitos; sin `pydantic` | `pydantic` (descartado) | Sin costo de importación/arranque en el Celeron y reglas verificables. Prohibidas las conversiones implícitas o silenciosas en fronteras (`ports.py`, UI, Excel, SQLite): fallar con error claro. (RF-06, RF-07, RF-09, RN-02, RN-04, RN-05). |
| Empaquetado | PyInstaller `--onedir`; evitar `--onefile` y *runtimes* web embebidos | PyInstaller `--onefile`; Electron/*runtimes* web | Arranque más rápido y actualización más sencilla en Celeron; sin navegador ni servidor (RF-14, RNF-01, RNF-09). |

## 3. Justificación por decisión

### 3.1 Python y uv

La combinación Python + `uv` busca un entorno reproducible y ligero: la misma resolución de dependencias puede reconstruirse en desarrollo y en el equipo destino sin arrastrar una herramienta pesada. Frente a `pip` + `venv`, `uv` reduce la ceremonia de creación y sincronización; frente a Poetry, evita una capa de configuración adicional para un equipo de unas 3 personas.

La configuración vigente fija **Python 3.14** (`requires-python = ">=3.14"`, `.python-version` = 3.14) y se evita **3.15 sin validar en las máquinas destino**: en un Intel Celeron ~1 GHz con 4 GB de RAM, cualquier cambio de versión debe comprobarse antes de prometerse. Como **RNF-09 no especifica rendimiento** y **RNF-10 deja freq/recuperación/contraseñas/auditoría/disponibilidad y soporte sin especificar**, no se fijan tiempos ni métricas: se elige lo que puede verificarse en destino. Como aspiración de diseño, Python y el entorno deben ser reemplazables sin afectar el contrato de datos.

**Estado vigente de la configuración:** `pyproject.toml` declara `openpyxl>=3.1.5` como dependencia de ejecución y, en el grupo `dev`, `pytest`, `ruff` y `ty`; el lockfile `uv.lock` está presente como artefacto de reproducibilidad. No hay secciones `[tool.*]`, suite de tests, CI ni pre-commit configurados: las herramientas están declaradas, pero aún no hay comandos de verificación predefinidos.

**Trazabilidad:** RNF-09 (rendimiento no especificado), RNF-10 (aspectos operativos no especificados / decisión abierta), RF-14 y RNF-01 (alcance de acceso reducido).

### 3.2 Tkinter/ttk

Tkinter/ttk pertenece a la biblioteca estándar, de modo que **no se necesita navegador ni servidor**: la consulta se muestra directamente en un cuadro de escritorio. El prototipo `prototypes/prototype_tkinter.py` fue verificado con `ttk.Treeview`, tema `vista` con *fallback* y fuente Segoe UI con *fallback*, y **sin emisión de PDF**; esa verificación reduce el riesgo de depender de una versión concreta de Tk.

Frente a PyQt/wxPython se evita una dependencia gráfica externa y su huella; frente a Web/Electron se evita un *runtime* web y un servidor en un equipo de 4 GB. En el Celeron, importar menos módulos mejora el arranque. Para la longevidad, la interfaz es la capa delgada: si cambia, los datos y las vistas siguen intactos.

**Trazabilidad:** RF-07 y RF-08 (consulta acumulada por cédula, sin distinguir rol), RF-09 (cuadro con cuatro columnas), RF-14 y RNF-01 (acceso restringido al área, unas 3 personas).

### 3.3 SQLite

SQLite requiere **ningún servicio**: es un archivo único con `schema.sql` explícito, `PRAGMA foreign_keys = ON`, vistas estables y una política de respaldo que deberá implementar la aplicación. Esto simplifica la operación sin administrador de base de datos y facilita conservar el modelo físico legible y portable como aspiración de diseño a largo plazo, sin convertir ese horizonte en una garantía.

**Estado verificado del esquema:** `PRAGMA foreign_keys = ON` existe en `schema.sql`; el modo WAL no se configura ni se adopta. WAL en una carpeta compartida SMB o almacenamiento de red no se considera seguro para concurrencia multi-PC. La operación prevista es con una base local por equipo o por turnos, un único escritor e intercambio controlado de respaldos. Cualquier evaluación de WAL se limita a una base local y requiere configuración y verificación en la conexión/apertura. El DDL no implementa por sí solo todas las reglas RN: RN-02, la validación real de `fecha_registro`, el registro de quién carga/asigna y el estado de respaldo requieren candados adicionales o responsabilidad explícita de la aplicación.

**Concurrencia en red:** SQLite con WAL en una carpeta compartida SMB o en almacenamiento de red no se considera seguro para concurrencia multi-PC. El despliegue debe limitarse a una base local por equipo o a operación por turnos, con un único escritor y intercambio controlado de respaldos. No se adopta sincronización ni repositorio de archivos compartidos como solución de concurrencia; no se asignan métricas de concurrencia porque `RNF-09` no las especifica.

**Interfaz Tkinter:** las operaciones de lectura o escritura que puedan prolongarse se ejecutan en `threading`, publicando resultados en `queue.Queue`; el hilo de UI los consume mediante `after()` y actualiza `ttk.Treeview` o formularios sin congelarse. Las escrituras SQLite se serializan con un único flujo de aplicación, `busy_timeout` y manejo explícito de `database is locked`; no se realizan escrituras desde workers sobre controles Tkinter.

En un Celeron con 4 GB, no ejecutar un motor de base de datos como servicio reduce consumo y puntos de falla. Frente a PostgreSQL/MySQL se descartan la instalación, el servicio y la administración continua, que no se justifican para unas 3 personas. Los respaldos atómicos y el esquema explícito responden a la necesidad de que la información siga disponible aunque se dañe un equipo; la granularidad de ese respaldo queda sujeta a lo no especificado en RNF-10.

**Trazabilidad:** RF-01 a RF-06 (registro único por periodo, datos de estudiante/docente/caso/empresa y tres tutores con rol), RF-09 y RF-19 (consolidado y respaldo), RF-20 y RN-10 (estado pendiente por falta de respaldo), RN-01, RN-02, RN-04, RN-05, RN-10 (reglas de negocio), RNF-06 (respaldo ante daño de un equipo).

### 3.4 openpyxl en modo `read_only`

La migración del histórico usa `openpyxl` con `read_only=True`, que **lee por *streaming*** y mantiene bajo el consumo de memoria frente a `pandas` en *runtime*. En un equipo de 4 GB, cargar todo un libro en memoria es un riesgo innecesario cuando solo se importan periodos pasados.

El modelo físico concentra cédula, nombres, apellidos, carrera, título del informe, periodo, fecha, empresa, RIF, dirección y tutores. Su aplicación a carga manual e importación sigue pendiente de implementar y validar; no todas las reglas `RN-01` a `RN-10` quedan protegidas por el DDL actual. Esta decisión **depende de RA-9 pendiente**: aún faltan 2 o 3 archivos Excel reales y se desconoce su estructura, por lo que no se fijan cantidades, años ni forma de columnas.

**Trazabilidad:** RF-13 (migración desde Excel), RN-01 a RN-10 (contrato de datos y reglas de negocio); dependencia explícita de RA-9 (Pendiente).

### 3.5 Calidad, tipos y validación

`ruff`, `ty` y `pytest` están declarados en el grupo `dev` de `pyproject.toml` y se usan **en desarrollo, no en el equipo destino**. Así se detectan errores y se valida el contrato antes del despliegue sin añadir peso al arranque del Celeron ni requerir herramientas en las máquinas de los usuarios.

La validación usa **`dataclasses` planos y validadores explícitos**; **no se adopta `pydantic`**. Así se evita costo de importación y arranque en el Celeron y se mantienen reglas verificables sin depender de una librería que pueda cambiar. Están **prohibidas las conversiones de tipo implícitas o silenciosas** en `ports.py`, UI, Excel y SQLite: no castear `str` a `int`, no usar `bool(...)` como validación y no ocultar `None` ni vacíos. Toda transformación en una frontera debe ser explícita y fallar con error claro. `respaldo_completo` se pasa siempre como `0`/`1` explícitos, sin depender de `DEFAULT 1`.

**Trazabilidad:** RF-06 (tres tutores con rol), RF-07 y RF-09 (consulta y cuadro), RN-02, RN-04 y RN-05 (reglas de tutores y consulta); RNF-09 (rendimiento no especificado).

### 3.6 Empaquetado `--onedir`

PyInstaller en modo `--onedir` ofrece **arranque más rápido** que `--onefile` en un Celeron, porque no debe descomprimir todo el ejecutable en cada inicio, y hace la **actualización más sencilla**: se reemplaza el contenido de la carpeta. Se evitan `--onefile` y los *runtimes* web embebidos, que añaden extracción o un navegador sin beneficio para este sistema.

El costo aceptado es mayor espacio en disco, pero se prefiere frente a un arranque lento o difícil de mantener. Para la longevidad, `--onedir` permite actualizar la capa delgada sin tocar la base de datos: el contrato de datos permanece estable mientras cambia el empaquetado.

**Trazabilidad:** RF-14 (acceso restringido al área), RNF-01 (alcance de acceso), RNF-09 (rendimiento no especificado, sin métricas inventadas).

### 3.7 Decisiones de alcance que eliminan dependencias

Estas decisiones del ERS reducen el stack porque **prohíben** dependencias enteras:

- **Sin emisión de constancias ni generación de PDF** (RF-10, RF-11, RF-12; RNF-02..RNF-05; RN-06..RN-09) → no se incluyen motores de PDF, firmas digitales, QR, numeración ni foliadores. La constancia se arma y emite de forma manual (RC-10).
- **Sin integración con SICEU** (RNF-08) → no se incluye cliente API ni integración con ese sistema.
- **Sin módulos de capítulos, horas, asistencia, evaluaciones ni cartas** (RF-18, RN-09) → no se construyen esos módulos.
- **Consulta acumulada sin distinción de rol** (RF-07, RF-08, RN-04, RN-05) → una sola vista consolidada, sin filtros por tutor académico, metodológico o institucional.
- **Estado pendiente por falta de respaldo** (RF-20, RN-10) → existe una columna en el esquema, pero `respaldo_completo` usa `DEFAULT 1`; el flujo que impida marcar respaldo completo sin verificarlo sigue pendiente. La aplicación debe escribir siempre `0`/`1` explícitos y no apoyarse en el valor por defecto; sigue pendiente definir quién valida el respaldo.
- **Núcleo Turén con enfermería hospitalaria y comunitaria** (RF-17, RF-21) → se trata como regla de dominio, no como otro núcleo ni como módulos adicionales.

## 4. Riesgos y trade-offs asumidos

- **Python 3.14 frente a 3.15 sin validar en máquinas destino.** La configuración vigente fija 3.14; 3.15 no se adopta sin probarlo en el Celeron/4 GB.
- **Estructura real de los Excel desconocida** (ERS sección 8): no se indicó cuántos archivos hay, desde qué año ni quién los custodia, y se desconoce si comparten estructura. Dependencia de **RA-9** y de personal que reincorpore los archivos de las PC de la universidad.
- **Ausencia de red/nube definida.** RNF-07 solo registra la preferencia de alojamiento gratuito; nube frente a operación sin conexión es **Decisión abierta** (ERS sección 9). No se diseña sincronización.
- **RNF-09 y RNF-10 sin especificar.** No hay tiempos de respuesta, concurrencia, frecuencia de respaldo, recuperación, contraseñas, auditoría, disponibilidad ni soporte definidos; no se inventan valores.
- **Modelo físico de constancia pendiente de archivo (RA-7).** El sistema solo resguarda datos; no genera salida de constancia.
- **Consistencia de referencias:** `RA-7` identifica la ausencia de un modelo real de constancia y la exigencia de emitir manualmente; `RA-9` identifica los archivos Excel reales pendientes para migrar. Ambas referencias se mantienen con esos alcances y no se convierten en decisiones de diseño adicionales.
- **Tkinter depende del Tk del sistema.** Mitigado por el prototipo verificado y por la rama de regresión; **no se asume Tk 9**.
- **`--onedir` ocupa más espacio que `--onefile`.** Se acepta a cambio de arranque y mantenibilidad.

## 5. Fuera de alcance / No-decisiones

**Prohibido por el ERS:**

- Emisión de constancias y generación de PDF (RF-10, RF-11, RF-12, RN-06, RN-09).
- Firma digital, QR, numeración y folio (RNF-02..RNF-05, RN-07, RN-08).
- Integración con SICEU (RNF-08).
- Módulos de capítulos, horas, asistencia, evaluaciones y cartas (RF-18, RN-09).
- Distinción de rol en la consulta (RF-08, RN-05).
- Otros núcleos distintos de Turén (RF-21).

**Decisión abierta:**

- Nube frente a operación sin conexión.
- Quién paga el alojamiento y quién da soporte (ERS sección 9).

**Pendiente:**

- Modelo real de constancia (RA-7).
- 2 o 3 archivos Excel reales (RA-9).
- E7 quedó sin respuesta y CERRADA en la primera ronda; no se infiere quién valida que la migración quedó correcta ni se reabre esa pregunta (ERS sección 8).

**No especificado:**

- RNF-09 (rendimiento) y RNF-10 (frecuencia de respaldo, recuperación, contraseñas, auditoría, disponibilidad y soporte).

## 6. Plan de regresión a Windows 7 (contingencia)

**Supuesto NO confirmado:** este plan aplica solo **si al desplegar en Turén se confirma Windows 7 en lugar de Windows 10**. No se afirma que Windows 7 esté confirmado.

**Regla inviolable:** el contrato de datos y el alcance del ERS permanecen intactos. Esta contingencia no modifica `schema.sql`, las vistas ni las reglas `RN-01` a `RN-10` ni convierte candados pendientes en decisiones cerradas.

**Cambios acotados en la rama de regresión:**

- Python **3.8.x** (arquitectura del equipo), sin introducir versiones no validadas en destino.
- Crear un `venv` con Python 3.8.x; no usar `uv` en la rama/entorno de contingencia.
- `requirements-win7.txt` anclado, para fijar las dependencias compatibles.
- Tkinter/ttk sin dependencias exclusivas de Tk 9.
- Validación con `dataclasses` y funciones puras en lugar de librerías modernas incompatibles.
- `openpyxl` con `read_only=True`.
- PyInstaller `--onedir` validado en el entorno Win7.

**Regla de oro:** mantener `domain/`, `db/` e `importers/` libres de imports de UI, y documentar el checklist de verificación en el equipo destino **antes de compilar**.

**Checklist sugerido** (solo pasos verificables; no se inventan comandos):

- Confirmar la versión de Python y de Tk en el equipo destino.
- Ejecutar `PRAGMA foreign_keys = ON`.
- No usar WAL sobre una carpeta SMB o almacenamiento de red para concurrencia multi-PC. Si se evalúa WAL para una base local, activarlo y verificarlo explícitamente en la conexión/apertura; esta configuración no está contenida en `schema.sql`.
- Validar las vistas y las reglas implementables; documentar separadamente las que siguen delegadas a UI/proceso.
- Verificar la lectura de Excel con `read_only=True`.
- Verificar el arranque del empaquetado `--onedir`.
- Confirmar que `domain/`, `db/` e `importers/` no importan `tkinter` ni módulos de UI.

---

Este ADR no modifica el ERS; cualquier cambio de alcance requiere primero actualizar `ERS.md`.
