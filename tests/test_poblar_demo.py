"""Pruebas headless de la base demo y de su CLI de población."""

from __future__ import annotations

import runpy
import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Callable, Optional, Sequence, cast

import pytest

from registro_tutorias_pasantias.composition import componer_aplicacion
from registro_tutorias_pasantias.config import resolver_ruta_db
from registro_tutorias_pasantias.datos_demo import (
    ResumenDemo,
    casos_demo,
    formatear_resumen,
    poblar_base_demo,
)

ESQUEMA = Path(__file__).resolve().parents[1] / "schema.sql"
CLI = Path(__file__).resolve().parents[1] / "scripts" / "poblar_demo.py"

_MainCli = Callable[[Optional[Sequence[str]]], int]


def _main_cli() -> _MainCli:
    modulo = runpy.run_path(str(CLI), run_name="poblar_demo_cli")
    return cast(_MainCli, modulo["main"])


def test_poblar_crea_base_usable_por_composicion(tmp_path: Path) -> None:
    ruta_db = tmp_path / "datos" / "demo.sqlite3"

    resumen = poblar_base_demo(ruta_db=ruta_db, ruta_esquema=ESQUEMA)

    assert isinstance(resumen, ResumenDemo)
    assert resumen.ruta_db == ruta_db
    assert ruta_db.is_file()
    assert list(ruta_db.parent.glob(".*.tmp")) == []
    assert resumen.total_casos == len(casos_demo())
    assert resumen.total_casos >= 14
    assert len(resumen.docentes) >= 4

    componentes = componer_aplicacion(ruta_db=ruta_db, ruta_esquema=ESQUEMA)
    assert componentes.ruta_db == ruta_db
    for docente in resumen.docentes:
        filas = componentes.servicio.consultar_por_cedula_docente(docente.cedula)
        assert tuple(filas) == docente.registros

    por_cedula = {docente.cedula: docente for docente in resumen.docentes}
    assert "E90000003" in por_cedula
    ana = por_cedula["V90000001"]
    assert len(ana.registros) >= 3
    assert len({fila.periodo for fila in ana.registros}) >= 3
    assert {fila.estado_respaldo for fila in ana.registros} == {
        "Respaldado",
        "Pendiente",
    }
    assert ana.pendientes == sum(
        1 for fila in ana.registros if fila.estado_respaldo == "Pendiente"
    )
    assert 0 < ana.pendientes < len(ana.registros)


def test_dataset_incluye_modalidades_respaldo_mixto_y_rol_otro(
    tmp_path: Path,
) -> None:
    ruta_db = tmp_path / "demo.sqlite3"
    poblar_base_demo(ruta_db=ruta_db, ruta_esquema=ESQUEMA)

    with closing(sqlite3.connect(ruta_db)) as conn:
        modalidades = {
            fila[0]
            for fila in conn.execute(
                "SELECT DISTINCT modalidad_pasantia FROM casos_pasantia"
            )
        }
        assert {"hospitalaria", "comunitaria", "no_aplica", "otro"} <= modalidades

        notas_modalidad = conn.execute(
            "SELECT nota_modalidad FROM casos_pasantia "
            "WHERE modalidad_pasantia = 'otro'"
        ).fetchall()
        assert notas_modalidad
        for fila in notas_modalidad:
            assert isinstance(fila[0], str)
            assert fila[0].strip()

        notas_rol = conn.execute(
            "SELECT rol_nota FROM caso_tutores WHERE rol = 'otro'"
        ).fetchall()
        assert notas_rol
        for fila in notas_rol:
            assert isinstance(fila[0], str)
            assert fila[0].strip()

        assert (
            conn.execute(
                "SELECT count(*) FROM caso_tutores WHERE respaldo_completo = 1"
            ).fetchone()[0]
            > 0
        )
        assert (
            conn.execute(
                "SELECT count(*) FROM caso_tutores WHERE respaldo_completo = 0"
            ).fetchone()[0]
            > 0
        )

        anios = {
            fila[0]
            for fila in conn.execute(
                "SELECT DISTINCT anio_academico FROM casos_pasantia"
            )
        }
        lapsos = {
            fila[0]
            for fila in conn.execute("SELECT DISTINCT lapso_orden FROM casos_pasantia")
        }
        assert len(anios) >= 3
        assert lapsos == {1, 2}


def test_no_sobrescribe_archivo_existente_sin_flag(tmp_path: Path) -> None:
    ruta_db = tmp_path / "existente.sqlite3"
    ruta_db.write_text("contenido previo", encoding="utf-8")

    with pytest.raises(ValueError) as excinfo:
        poblar_base_demo(ruta_db=ruta_db, ruta_esquema=ESQUEMA)

    assert str(ruta_db) in str(excinfo.value)
    assert "--sobrescribir" in str(excinfo.value)
    assert ruta_db.read_text(encoding="utf-8") == "contenido previo"
    assert list(tmp_path.glob(".*.tmp")) == []


def test_sobrescribir_reemplaza_base_existente_por_valida(tmp_path: Path) -> None:
    ruta_db = tmp_path / "existente.sqlite3"
    ruta_db.write_text("esto no es una base sqlite", encoding="utf-8")

    resumen = poblar_base_demo(ruta_db=ruta_db, ruta_esquema=ESQUEMA, sobrescribir=True)

    assert ruta_db.is_file()
    assert resumen.total_casos >= 14
    with closing(sqlite3.connect(ruta_db)) as conn:
        assert conn.execute("SELECT count(*) FROM casos_pasantia").fetchone() == (
            resumen.total_casos,
        )
        assert (
            conn.execute(
                "SELECT count(*) FROM caso_tutores WHERE rol = 'otro'"
            ).fetchone()[0]
            >= 1
        )


def test_destino_directorio_falla(tmp_path: Path) -> None:
    directorio = tmp_path / "carpeta.sqlite3"
    directorio.mkdir()

    with pytest.raises(ValueError) as excinfo:
        poblar_base_demo(ruta_db=directorio, ruta_esquema=ESQUEMA, sobrescribir=True)

    assert str(directorio) in str(excinfo.value)


@pytest.mark.parametrize("valor", [1, 0, "true", None])
def test_sobrescribir_no_bool_falla(tmp_path: Path, valor: object) -> None:
    with pytest.raises(TypeError):
        poblar_base_demo(
            ruta_db=tmp_path / "demo.sqlite3",
            ruta_esquema=ESQUEMA,
            sobrescribir=cast(bool, valor),
        )


def test_cli_crea_base_e_imprime_cedula_formateada(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ruta_db = tmp_path / "cli.sqlite3"
    main = _main_cli()

    codigo = main(["--db", str(ruta_db), "--esquema", str(ESQUEMA)])

    assert codigo == 0
    salida = capsys.readouterr()
    assert salida.err == ""
    assert str(ruta_db) in salida.out
    assert "V-90.000.001" in salida.out
    assert "uv run registro-tutorias-pasantias" in salida.out
    assert ruta_db.is_file()


def test_cli_falla_si_base_existente_sin_sobrescribir(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ruta_db = tmp_path / "cli.sqlite3"
    ruta_db.write_text("contenido previo", encoding="utf-8")
    main = _main_cli()

    codigo = main(["--db", str(ruta_db), "--esquema", str(ESQUEMA)])

    assert codigo == 1
    salida = capsys.readouterr()
    assert salida.out == ""
    assert "--sobrescribir" in salida.err
    assert ruta_db.read_text(encoding="utf-8") == "contenido previo"


def test_cli_usa_entorno_igual_que_la_app(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    ruta_db = tmp_path / "entorno" / "app.sqlite3"
    monkeypatch.setenv("REGISTRO_TUTORIAS_DB", str(ruta_db))
    monkeypatch.setenv("REGISTRO_TUTORIAS_ESQUEMA", str(ESQUEMA))
    main = _main_cli()

    codigo = main([])

    assert codigo == 0
    capsys.readouterr()
    assert ruta_db.is_file()
    assert resolver_ruta_db() == ruta_db

    componentes = componer_aplicacion()
    assert componentes.ruta_db == ruta_db
    filas = componentes.servicio.consultar_por_cedula_docente("V-90.000.001")
    assert len(filas) > 0


def test_determinismo_dos_ejecuciones(tmp_path: Path) -> None:
    ruta_db = tmp_path / "demo.sqlite3"

    primero = poblar_base_demo(ruta_db=ruta_db, ruta_esquema=ESQUEMA, sobrescribir=True)
    segundo = poblar_base_demo(ruta_db=ruta_db, ruta_esquema=ESQUEMA, sobrescribir=True)

    assert primero.ruta_db == segundo.ruta_db
    assert primero.total_casos == segundo.total_casos
    assert primero.docentes == segundo.docentes
    assert formatear_resumen(primero) == formatear_resumen(segundo)
