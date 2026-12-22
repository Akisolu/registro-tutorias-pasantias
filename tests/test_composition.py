"""Pruebas de composición de dependencias de la aplicación."""

from __future__ import annotations

import sqlite3
from contextlib import closing
from pathlib import Path

import pytest

from domain.ports import (
    CasoPasantia,
    Docente,
    Empresa,
    Estudiante,
    TutorAsignado,
)
from infrastructure.backup_store import SqliteBackupStore
from infrastructure.excel_reader import OpenpyxlExcelReader
from infrastructure.sqlite_caso_repository import SqliteCasoRepository
from registro_tutorias_pasantias.composition import (
    ComponentesApp,
    componer_aplicacion,
)
from registro_tutorias_pasantias.servicios import ServicioAplicacion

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


def test_composicion_inicial_crea_base_y_dependencias(tmp_path: Path) -> None:
    ruta_db = tmp_path / "datos" / "registro_tutorias.sqlite3"

    componentes = componer_aplicacion(ruta_db=ruta_db, ruta_esquema=ESQUEMA)

    assert isinstance(componentes, ComponentesApp)
    assert componentes.ruta_db == ruta_db
    assert isinstance(componentes.repositorio, SqliteCasoRepository)
    assert isinstance(componentes.excel_reader, OpenpyxlExcelReader)
    assert isinstance(componentes.backup_store, SqliteBackupStore)
    assert isinstance(componentes.servicio, ServicioAplicacion)
    assert ruta_db.is_file()

    with closing(sqlite3.connect(ruta_db)) as conn:
        objetos = set(
            conn.execute(
                "SELECT type, name FROM sqlite_master WHERE name IN "
                "('casos_pasantia', 'caso_tutores', 'v_consulta_docente')"
            ).fetchall()
        )
    assert ("table", "casos_pasantia") in objetos
    assert ("table", "caso_tutores") in objetos
    assert ("view", "v_consulta_docente") in objetos


def test_composicion_sobre_base_existente_conserva_datos(tmp_path: Path) -> None:
    ruta_db = tmp_path / "datos" / "registro_tutorias.sqlite3"
    primera = componer_aplicacion(ruta_db=ruta_db, ruta_esquema=ESQUEMA)
    caso_id = primera.repositorio.registrar_caso(_caso(respaldo_completo=True))
    assert caso_id >= 1

    segunda = componer_aplicacion(ruta_db=ruta_db, ruta_esquema=ESQUEMA)

    resultados = segunda.servicio.consultar_por_cedula_docente("E-1.234.567")
    assert len(resultados) == 1
    assert resultados[0].nombre_estudiante == "Ana Pérez"
    assert resultados[0].cedula_estudiante == "V12345678"
    assert resultados[0].titulo_informe == "Informe final"
    assert resultados[0].periodo == "I-2026"
    assert resultados[0].estado_respaldo == "Respaldado"

    with closing(sqlite3.connect(segunda.ruta_db)) as conn:
        assert conn.execute("SELECT count(*) FROM casos_pasantia").fetchone() == (1,)


def test_composicion_falla_si_ruta_db_es_directorio(tmp_path: Path) -> None:
    directorio = tmp_path / "datos.sqlite3"
    directorio.mkdir()

    with pytest.raises(ValueError):
        componer_aplicacion(ruta_db=directorio, ruta_esquema=ESQUEMA)


def test_composicion_falla_con_base_corrupta(tmp_path: Path) -> None:
    ruta_db = tmp_path / "corrupta.sqlite3"
    ruta_db.write_text("esto no es una base sqlite", encoding="utf-8")

    with pytest.raises(ValueError) as excinfo:
        componer_aplicacion(ruta_db=ruta_db, ruta_esquema=ESQUEMA)
    assert str(ruta_db) in str(excinfo.value)


def test_composicion_falla_con_archivo_existente_vacio(tmp_path: Path) -> None:
    ruta_db = tmp_path / "vacia.sqlite3"
    ruta_db.write_bytes(b"")

    with pytest.raises(ValueError) as excinfo:
        componer_aplicacion(ruta_db=ruta_db, ruta_esquema=ESQUEMA)
    assert str(ruta_db) in str(excinfo.value)
