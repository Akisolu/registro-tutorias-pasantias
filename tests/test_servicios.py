"""Pruebas del servicio de aplicación y del conteo de pendientes."""

from __future__ import annotations

import sqlite3
from contextlib import closing
from pathlib import Path

import pytest

from domain.ports import (
    CasoPasantia,
    ConsultaDocente,
    Docente,
    Empresa,
    Estudiante,
    TutorAsignado,
)
from registro_tutorias_pasantias.composition import componer_aplicacion
from registro_tutorias_pasantias.servicios import _contar_pendientes

ESQUEMA = Path(__file__).resolve().parents[1] / "schema.sql"


def _caso(
    *,
    respaldo_completo: bool,
    cedula_estudiante: str = "V-12.345.678",
    rif: str = "J-12345678-9",
    lapso: int = 1,
    titulo_informe: str = "Informe final",
) -> CasoPasantia:
    return CasoPasantia(
        estudiante=Estudiante(
            cedula=cedula_estudiante,
            nombres="Ana",
            apellidos="Pérez",
            carrera="Enfermería",
        ),
        empresa=Empresa(rif=rif, nombre="Hospital", direccion="Turén"),
        anio_academico=2026,
        lapso_orden=lapso,
        fecha_registro="2026-03-15",
        titulo_informe=titulo_informe,
        tutores=(
            TutorAsignado(
                docente=Docente(
                    cedula="E-1.234.567", nombres="Luis", apellidos="Gómez"
                ),
                rol="academico",
                respaldo_completo=respaldo_completo,
            ),
        ),
    )


def _consulta(estado_respaldo: str) -> ConsultaDocente:
    return ConsultaDocente(
        nombre_estudiante="Ana Pérez",
        cedula_estudiante="V12345678",
        carrera_estudiante="Enfermería",
        titulo_informe="Informe final",
        periodo="I-2026",
        estado_respaldo=estado_respaldo,
    )


def test_servicio_consulta_y_respaldo_no_sobrescribe(tmp_path: Path) -> None:
    componentes = componer_aplicacion(
        ruta_db=tmp_path / "datos" / "registro_tutorias.sqlite3",
        ruta_esquema=ESQUEMA,
    )
    componentes.repositorio.registrar_caso(_caso(respaldo_completo=True))
    componentes.repositorio.registrar_caso(
        _caso(
            respaldo_completo=False,
            cedula_estudiante="V-87.654.321",
            rif="J-87654321-0",
            lapso=2,
            titulo_informe="Protocolo comunitario",
        )
    )

    resultados = componentes.servicio.consultar_por_cedula_docente("E-1.234.567")
    assert len(resultados) == 2
    assert [(fila.periodo, fila.estado_respaldo) for fila in resultados] == [
        ("I-2026", "Respaldado"),
        ("II-2026", "Pendiente"),
    ]
    assert resultados[1].titulo_informe == "Protocolo comunitario"

    docente = componentes.servicio.consultar_docente_por_cedula("E-1.234.567")
    assert docente == Docente(cedula="E1234567", nombres="Luis", apellidos="Gómez")
    assert componentes.servicio.consultar_docente_por_cedula("V-99.999.999") is None

    destino = tmp_path / "respaldo.sqlite3"
    primero = componentes.servicio.crear_respaldo(destino)
    assert primero == destino
    assert primero.is_file()
    with closing(sqlite3.connect(primero)) as conn:
        assert conn.execute("SELECT count(*) FROM casos_pasantia").fetchone() == (2,)
        assert conn.execute(
            "SELECT count(*) FROM caso_tutores WHERE respaldo_completo = 1"
        ).fetchone() == (1,)
        assert conn.execute(
            "SELECT count(*) FROM caso_tutores WHERE respaldo_completo = 0"
        ).fetchone() == (1,)

    primero.write_text("respaldo anterior", encoding="utf-8")
    segundo = componentes.servicio.crear_respaldo(destino)

    assert segundo == tmp_path / "respaldo_1.sqlite3"
    assert primero.read_text(encoding="utf-8") == "respaldo anterior"
    with closing(sqlite3.connect(segundo)) as conn:
        assert conn.execute("SELECT count(*) FROM casos_pasantia").fetchone() == (2,)


def test_contar_pendientes_valida_estados() -> None:
    resultados = (_consulta("Pendiente"), _consulta("Respaldado"))
    assert _contar_pendientes(resultados) == 1

    with pytest.raises(ValueError):
        _contar_pendientes((_consulta("Desconocido"),))


def test_contar_pendientes_secuencia_vacia() -> None:
    assert _contar_pendientes(()) == 0


def test_contar_pendientes_estados_mixtos() -> None:
    resultados = (
        _consulta("Pendiente"),
        _consulta("Respaldado"),
        _consulta("Pendiente"),
    )
    assert _contar_pendientes(resultados) == 2


def test_contar_pendientes_estado_desconocido_incluye_valor() -> None:
    with pytest.raises(ValueError) as excinfo:
        _contar_pendientes((_consulta("Desconocido"),))
    assert "Desconocido" in str(excinfo.value)
