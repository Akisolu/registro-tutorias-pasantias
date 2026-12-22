"""Datos ficticios deterministas para poblar una base SQLite de demostración.

Todos los nombres, cédulas, RIF, empresas, títulos y fechas son inventados y
solo sirven para probar o demostrar la aplicación. El generador no usa
aleatoriedad ni la fecha actual: cada ejecución produce exactamente los mismos
casos. Este módulo no depende de ``tkinter`` ni de ``openpyxl``.
"""

from __future__ import annotations

import os
import tempfile
from contextlib import suppress
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from domain.normalizacion import formatear_cedula, normalizar_cedula
from domain.ports import (
    CasoPasantia,
    ConsultaDocente,
    Docente,
    Empresa,
    Estudiante,
    TutorAsignado,
)
from infrastructure.sqlite_caso_repository import SqliteCasoRepository
from registro_tutorias_pasantias.config import (
    resolver_ruta_db,
    resolver_ruta_esquema,
)
from registro_tutorias_pasantias.servicios import _contar_pendientes


@dataclass(frozen=True)
class ResumenDocente:
    cedula: str
    nombre_completo: str
    registros: Tuple[ConsultaDocente, ...]
    pendientes: int


@dataclass(frozen=True)
class ResumenDemo:
    ruta_db: Path
    total_casos: int
    docentes: Tuple[ResumenDocente, ...]


_DOCENTE_ANA = Docente(
    cedula="V-90.000.001",
    nombres="Ana",
    apellidos="Ficticia Demo",
)
_DOCENTE_LUIS = Docente(
    cedula="V-90.000.002",
    nombres="Luis",
    apellidos="Ejemplo Prueba",
)
_DOCENTE_ELENA = Docente(
    cedula="E-90.000.003",
    nombres="Elena",
    apellidos="Muestra Ficticia",
)
_DOCENTE_CARLOS = Docente(
    cedula="V-90.000.004",
    nombres="Carlos",
    apellidos="Simulado Demo",
)

_ESTUDIANTE_1 = Estudiante(
    cedula="V-91.000.001",
    nombres="María",
    apellidos="Estudiante Demo",
    carrera="Enfermería",
)
_ESTUDIANTE_2 = Estudiante(
    cedula="V-91.000.002",
    nombres="José",
    apellidos="Alumno Ficticio",
    carrera="Enfermería",
)
_ESTUDIANTE_3 = Estudiante(
    cedula="V-91.000.003",
    nombres="Paula",
    apellidos="Prueba Académica",
    carrera="Administración",
)
_ESTUDIANTE_4 = Estudiante(
    cedula="V-91.000.004",
    nombres="Pedro",
    apellidos="Dato Simulado",
    carrera="Contaduría Pública",
)
_ESTUDIANTE_5 = Estudiante(
    cedula="V-91.000.005",
    nombres="Lucía",
    apellidos="Ejemplo Informático",
    carrera="Informática",
)
_ESTUDIANTE_6 = Estudiante(
    cedula="V-91.000.006",
    nombres="Diego",
    apellidos="Ficticio Enfermero",
    carrera="Enfermería",
)
_ESTUDIANTE_7 = Estudiante(
    cedula="V-91.000.007",
    nombres="Sofía",
    apellidos="Muestra Administrativa",
    carrera="Administración",
)
_ESTUDIANTE_8 = Estudiante(
    cedula="V-91.000.008",
    nombres="Andrés",
    apellidos="Simulado Contable",
    carrera="Contaduría Pública",
)
_ESTUDIANTE_9 = Estudiante(
    cedula="V-91.000.009",
    nombres="Valeria",
    apellidos="Prueba Informática",
    carrera="Informática",
)
_ESTUDIANTE_10 = Estudiante(
    cedula="V-91.000.010",
    nombres="Tomás",
    apellidos="Demo Paciente",
    carrera="Enfermería",
)

_EMPRESA_1 = Empresa(
    rif="J-90.000.001-0",
    nombre="Empresa Ficticia Uno, C.A.",
    direccion="Av. Demo, Turén, Portuguesa (dirección ficticia)",
)
_EMPRESA_2 = Empresa(
    rif="J-90.000.002-0",
    nombre="Empresa Ficticia Dos, C.A.",
    direccion="Calle Prueba, Turén, Portuguesa (dirección ficticia)",
)
_EMPRESA_3 = Empresa(
    rif="G-90.000.003-0",
    nombre="Clínica Simulada Turén, C.A.",
    direccion="Av. Salud Ficticia, Turén, Portuguesa (dirección ficticia)",
)
_EMPRESA_4 = Empresa(
    rif="J-90.000.004-0",
    nombre="Cooperativa Ejemplo Comunitaria, R.L.",
    direccion="Sector Demo, Turén, Portuguesa (dirección ficticia)",
)


def _caso(
    *,
    estudiante: Estudiante,
    empresa: Empresa,
    anio_academico: int,
    lapso_orden: int,
    fecha_registro: str,
    titulo_informe: str,
    tutores: Tuple[TutorAsignado, ...],
    modalidad_pasantia: Optional[str] = None,
    nota_modalidad: Optional[str] = None,
) -> CasoPasantia:
    return CasoPasantia(
        estudiante=estudiante,
        empresa=empresa,
        anio_academico=anio_academico,
        lapso_orden=lapso_orden,
        fecha_registro=fecha_registro,
        titulo_informe=titulo_informe,
        tutores=tutores,
        modalidad_pasantia=modalidad_pasantia,
        nota_modalidad=nota_modalidad,
    )


def _tutor(
    docente: Docente,
    rol: str,
    *,
    respaldo_completo: bool,
    rol_nota: Optional[str] = None,
    observacion_respaldo: Optional[str] = None,
) -> TutorAsignado:
    return TutorAsignado(
        docente=docente,
        rol=rol,
        rol_nota=rol_nota,
        respaldo_completo=respaldo_completo,
        observacion_respaldo=observacion_respaldo,
    )


def casos_demo() -> Tuple[CasoPasantia, ...]:
    """Devuelve el conjunto ficticio y determinista de casos de demostración."""
    return (
        _caso(
            estudiante=_ESTUDIANTE_1,
            empresa=_EMPRESA_3,
            anio_academico=2023,
            lapso_orden=1,
            fecha_registro="2023-04-10",
            titulo_informe="Informe de prácticas hospitalarias (ficticio)",
            modalidad_pasantia="hospitalaria",
            tutores=(
                _tutor(_DOCENTE_ANA, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_LUIS, "metodologico", respaldo_completo=True),
                _tutor(_DOCENTE_ELENA, "institucional", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_2,
            empresa=_EMPRESA_4,
            anio_academico=2023,
            lapso_orden=1,
            fecha_registro="2023-05-02",
            titulo_informe="Proyecto comunitario de enfermería (ficticio)",
            modalidad_pasantia="comunitaria",
            tutores=(
                _tutor(_DOCENTE_ANA, "metodologico", respaldo_completo=False),
                _tutor(_DOCENTE_CARLOS, "institucional", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_3,
            empresa=_EMPRESA_1,
            anio_academico=2023,
            lapso_orden=2,
            fecha_registro="2023-10-16",
            titulo_informe="Informe administrativo de pasantía (ficticio)",
            modalidad_pasantia="no_aplica",
            tutores=(
                _tutor(_DOCENTE_ANA, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_LUIS, "institucional", respaldo_completo=False),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_4,
            empresa=_EMPRESA_2,
            anio_academico=2023,
            lapso_orden=2,
            fecha_registro="2023-11-08",
            titulo_informe="Análisis contable de campo (ficticio)",
            modalidad_pasantia="otro",
            nota_modalidad="Pasantía de investigación de campo (dato ficticio)",
            tutores=(
                _tutor(_DOCENTE_LUIS, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_CARLOS, "metodologico", respaldo_completo=True),
                _tutor(_DOCENTE_ELENA, "institucional", respaldo_completo=False),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_5,
            empresa=_EMPRESA_1,
            anio_academico=2024,
            lapso_orden=1,
            fecha_registro="2024-03-20",
            titulo_informe="Sistema de inventario en pasantía (ficticio)",
            modalidad_pasantia="no_aplica",
            tutores=(
                _tutor(_DOCENTE_ANA, "institucional", respaldo_completo=False),
                _tutor(_DOCENTE_ELENA, "academico", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_6,
            empresa=_EMPRESA_3,
            anio_academico=2024,
            lapso_orden=1,
            fecha_registro="2024-04-15",
            titulo_informe="Rotación hospitalaria simulada (ficticio)",
            modalidad_pasantia="hospitalaria",
            tutores=(
                _tutor(_DOCENTE_LUIS, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_CARLOS, "metodologico", respaldo_completo=False),
                _tutor(
                    _DOCENTE_ANA,
                    "otro",
                    rol_nota="Coordinación de prácticas (dato ficticio)",
                    respaldo_completo=True,
                ),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_7,
            empresa=_EMPRESA_2,
            anio_academico=2024,
            lapso_orden=2,
            fecha_registro="2024-10-09",
            titulo_informe="Plan de mejora administrativa (ficticio)",
            modalidad_pasantia="comunitaria",
            tutores=(
                _tutor(_DOCENTE_CARLOS, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_ELENA, "metodologico", respaldo_completo=False),
                _tutor(_DOCENTE_LUIS, "institucional", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_8,
            empresa=_EMPRESA_1,
            anio_academico=2024,
            lapso_orden=2,
            fecha_registro="2024-11-05",
            titulo_informe="Auditoría de cuentas de demostración (ficticio)",
            modalidad_pasantia="no_aplica",
            tutores=(
                _tutor(_DOCENTE_ANA, "academico", respaldo_completo=False),
                _tutor(_DOCENTE_LUIS, "metodologico", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_9,
            empresa=_EMPRESA_2,
            anio_academico=2024,
            lapso_orden=2,
            fecha_registro="2024-11-18",
            titulo_informe="Aplicación web de prueba (ficticio)",
            modalidad_pasantia=None,
            tutores=(
                _tutor(_DOCENTE_ELENA, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_CARLOS, "institucional", respaldo_completo=False),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_10,
            empresa=_EMPRESA_3,
            anio_academico=2025,
            lapso_orden=1,
            fecha_registro="2025-03-12",
            titulo_informe="Cuidados hospitalarios demostrativos (ficticio)",
            modalidad_pasantia="hospitalaria",
            tutores=(
                _tutor(_DOCENTE_ANA, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_LUIS, "metodologico", respaldo_completo=False),
                _tutor(_DOCENTE_ELENA, "institucional", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_1,
            empresa=_EMPRESA_4,
            anio_academico=2025,
            lapso_orden=1,
            fecha_registro="2025-04-22",
            titulo_informe="Jornada comunitaria de ejemplo (ficticio)",
            modalidad_pasantia="comunitaria",
            tutores=(
                _tutor(_DOCENTE_CARLOS, "academico", respaldo_completo=False),
                _tutor(_DOCENTE_ANA, "metodologico", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_2,
            empresa=_EMPRESA_3,
            anio_academico=2025,
            lapso_orden=1,
            fecha_registro="2025-05-06",
            titulo_informe="Informe clínico simulado (ficticio)",
            modalidad_pasantia="hospitalaria",
            tutores=(
                _tutor(_DOCENTE_LUIS, "academico", respaldo_completo=True),
                _tutor(_DOCENTE_ELENA, "metodologico", respaldo_completo=False),
                _tutor(_DOCENTE_CARLOS, "institucional", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_3,
            empresa=_EMPRESA_1,
            anio_academico=2025,
            lapso_orden=2,
            fecha_registro="2025-10-14",
            titulo_informe="Diagnóstico administrativo final (ficticio)",
            modalidad_pasantia="no_aplica",
            tutores=(
                _tutor(_DOCENTE_ANA, "institucional", respaldo_completo=True),
                _tutor(_DOCENTE_LUIS, "academico", respaldo_completo=False),
                _tutor(_DOCENTE_ELENA, "metodologico", respaldo_completo=True),
            ),
        ),
        _caso(
            estudiante=_ESTUDIANTE_4,
            empresa=_EMPRESA_2,
            anio_academico=2025,
            lapso_orden=2,
            fecha_registro="2025-11-03",
            titulo_informe="Pasantía especial mixta (ficticio)",
            modalidad_pasantia="otro",
            nota_modalidad="Pasantía especial en modalidad mixta (dato ficticio)",
            tutores=(
                _tutor(_DOCENTE_ANA, "academico", respaldo_completo=False),
                _tutor(_DOCENTE_CARLOS, "metodologico", respaldo_completo=True),
            ),
        ),
    )


def _docentes_unicos(casos: Tuple[CasoPasantia, ...]) -> Dict[str, Docente]:
    docentes: Dict[str, Docente] = {}
    for caso in casos:
        for tutor in caso.tutores:
            cedula = normalizar_cedula(tutor.docente.cedula)
            existente = docentes.get(cedula)
            if existente is None:
                docentes[cedula] = tutor.docente
            elif (existente.nombres, existente.apellidos) != (
                tutor.docente.nombres,
                tutor.docente.apellidos,
            ):
                raise ValueError(
                    f"cédula {cedula} aparece con datos docentes distintos en los "
                    "datos demo"
                )
    return docentes


def poblar_base_demo(
    ruta_db: Optional[Path] = None,
    ruta_esquema: Optional[Path] = None,
    sobrescribir: bool = False,
) -> ResumenDemo:
    """Construye y coloca una base SQLite poblada con los casos ficticios."""
    if not isinstance(sobrescribir, bool):
        raise TypeError(
            f"sobrescribir debe ser bool exacto; se recibió "
            f"{type(sobrescribir).__name__}"
        )

    ruta_final = resolver_ruta_db(ruta_db)
    esquema = resolver_ruta_esquema(ruta_esquema)

    if ruta_final.exists():
        if not ruta_final.is_file():
            raise ValueError(
                f"la ruta de la base de datos existe pero no es un archivo: "
                f"{ruta_final}"
            )
        if not sobrescribir:
            raise ValueError(
                f"la base de datos ya existe en {ruta_final}; use --sobrescribir "
                "para reemplazarla"
            )

    casos = casos_demo()
    docentes = _docentes_unicos(casos)

    ruta_final.parent.mkdir(parents=True, exist_ok=True)
    descriptor, nombre_temporal = tempfile.mkstemp(
        dir=str(ruta_final.parent),
        prefix=f".{ruta_final.stem}-",
        suffix=".tmp",
    )
    os.close(descriptor)
    ruta_temporal = Path(nombre_temporal)

    try:
        repositorio = SqliteCasoRepository(ruta_temporal, esquema=esquema)
        for caso in casos:
            repositorio.registrar_caso(caso)

        resumenes: List[ResumenDocente] = []
        for cedula in sorted(docentes):
            docente = docentes[cedula]
            registros = tuple(repositorio.consultar_por_cedula_docente(cedula))
            pendientes = _contar_pendientes(registros)
            resumenes.append(
                ResumenDocente(
                    cedula=cedula,
                    nombre_completo=f"{docente.nombres} {docente.apellidos}",
                    registros=registros,
                    pendientes=pendientes,
                )
            )
        os.replace(ruta_temporal, ruta_final)
    except BaseException:
        with suppress(OSError):
            ruta_temporal.unlink()
        raise

    return ResumenDemo(
        ruta_db=ruta_final,
        total_casos=len(casos),
        docentes=tuple(resumenes),
    )


def formatear_resumen(resumen: ResumenDemo) -> str:
    """Devuelve un resumen legible de la base demo recién poblada."""
    lineas: List[str] = [
        f"Base de datos demo poblada: {resumen.ruta_db}",
        f"Total de casos ficticios: {resumen.total_casos}",
        "",
        "Docentes ficticios (use una cédula para consultar en la app):",
    ]
    for docente in resumen.docentes:
        respaldados = len(docente.registros) - docente.pendientes
        lineas.append(
            f"- {formatear_cedula(docente.cedula)} — {docente.nombre_completo}: "
            f"{len(docente.registros)} registro(s), "
            f"{docente.pendientes} pendiente(s), "
            f"{respaldados} respaldado(s)"
        )
    lineas.append("")
    if resumen.docentes:
        ejemplo = formatear_cedula(resumen.docentes[0].cedula)
        lineas.append("Puede abrir la app con: uv run registro-tutorias-pasantias")
        lineas.append(f"y consultar, por ejemplo, la cédula {ejemplo}.")
    else:
        lineas.append("No hay docentes en el resumen.")
    return "\n".join(lineas)
