"""Validación en la frontera de Excel antes de construir el dominio."""

from pathlib import Path

import pytest
from openpyxl import Workbook

from infrastructure.excel_reader import OpenpyxlExcelReader

CABECERAS = [
    "cedula_estudiante",
    "nombres_estudiante",
    "apellidos_estudiante",
    "carrera",
    "rif_empresa",
    "nombre_empresa",
    "direccion_empresa",
    "anio_academico",
    "lapso_orden",
    "fecha_registro",
    "titulo_informe",
    "modalidad_pasantia",
    "nota_modalidad",
    "docente_1_cedula",
    "docente_1_nombres",
    "docente_1_apellidos",
    "docente_1_rol",
    "docente_1_rol_nota",
    "docente_1_respaldo_completo",
    "docente_1_observacion_respaldo",
]


def _fila(**cambios: object) -> list:
    fila: list = [
        "V-12.345.678",
        "Ana",
        "Pérez",
        "Enfermería",
        "J-12345678-9",
        "Hospital",
        "Turén",
        2026,
        1,
        "2026-03-15",
        "Informe final",
        "hospitalaria",
        None,
        "E-1.234.567",
        "Luis",
        "Gómez",
        "academico",
        None,
        1,
        None,
    ]
    nombres = {nombre: indice for indice, nombre in enumerate(CABECERAS)}
    for clave, valor in cambios.items():
        fila[nombres[clave]] = valor
    return fila


def _excel(tmp_path: Path, filas: list, cabeceras: list = CABECERAS) -> Path:
    libro = Workbook()
    hoja = libro.active
    hoja.append(cabeceras)
    for fila in filas:
        hoja.append(fila)
    ruta = tmp_path / "historico.xlsx"
    libro.save(ruta)
    return ruta


def test_lectura_normaliza_y_valida(tmp_path: Path) -> None:
    ruta = _excel(tmp_path, [_fila()])
    casos = OpenpyxlExcelReader().leer_casos(ruta)
    assert len(casos) == 1
    caso = casos[0]
    assert caso.estudiante.cedula == "V12345678"
    assert caso.empresa.rif == "J123456789"
    assert caso.anio_academico == 2026
    assert caso.fecha_registro == "2026-03-15"
    assert caso.modalidad_pasantia == "hospitalaria"
    assert len(caso.tutores) == 1
    assert caso.tutores[0].respaldo_completo is True
    assert caso.tutores[0].docente.cedula == "E1234567"


def test_respaldo_cero_explicito(tmp_path: Path) -> None:
    ruta = _excel(tmp_path, [_fila(docente_1_respaldo_completo="0")])
    caso = OpenpyxlExcelReader().leer_casos(ruta)[0]
    assert caso.tutores[0].respaldo_completo is False


def test_respaldo_ambiguo_falla(tmp_path: Path) -> None:
    ruta = _excel(tmp_path, [_fila(docente_1_respaldo_completo="quizá")])
    with pytest.raises(ValueError):
        OpenpyxlExcelReader().leer_casos(ruta)


def test_fecha_invalida_falla_antes_de_construir_el_caso(tmp_path: Path) -> None:
    ruta = _excel(tmp_path, [_fila(fecha_registro="15/03/2026")])
    with pytest.raises(ValueError):
        OpenpyxlExcelReader().leer_casos(ruta)


def test_falta_columna_obligatoria(tmp_path: Path) -> None:
    cabeceras = [c for c in CABECERAS if c != "titulo_informe"]
    ruta = _excel(tmp_path, [], cabeceras=cabeceras)
    with pytest.raises(ValueError, match="titulo_informe"):
        OpenpyxlExcelReader().leer_casos(ruta)


def test_rol_otro_sin_nota_falla(tmp_path: Path) -> None:
    ruta = _excel(tmp_path, [_fila(docente_1_rol="otro")])
    with pytest.raises(ValueError):
        OpenpyxlExcelReader().leer_casos(ruta)
