"""Respaldos consistentes y ruta final devuelta."""

import sqlite3
from contextlib import closing
from pathlib import Path

import pytest

from infrastructure.backup_store import SqliteBackupStore

ESQUEMA = Path(__file__).resolve().parents[1] / "schema.sql"


def _origen(tmp_path: Path, nombre: str = "casos.sqlite3") -> Path:
    ruta = tmp_path / nombre
    with closing(sqlite3.connect(ruta)) as conn:
        conn.executescript(ESQUEMA.read_text(encoding="utf-8"))
        conn.execute("INSERT INTO carreras (nombre) VALUES ('Enfermería')")
        conn.commit()
    return ruta


def test_respaldo_consistente_y_ruta_devuelta(tmp_path: Path) -> None:
    origen = _origen(tmp_path)
    destino = tmp_path / "respaldo.sqlite3"

    final = SqliteBackupStore(origen).crear_respaldo(destino)

    assert final == destino
    assert final.is_file()
    with sqlite3.connect(final) as conn:
        filas = conn.execute("SELECT nombre FROM carreras").fetchall()
    assert filas == [("Enfermería",)]


def test_origen_con_caracteres_reservados_en_la_ruta(tmp_path: Path) -> None:
    directorio = tmp_path / "datos 100%"
    directorio.mkdir()
    origen = _origen(directorio, "casos 100%.sqlite3")
    destino = tmp_path / "respaldo.sqlite3"

    final = SqliteBackupStore(origen).crear_respaldo(destino)

    with sqlite3.connect(final) as conn:
        filas = conn.execute("SELECT nombre FROM carreras").fetchall()
    assert filas == [("Enfermería",)]


def test_destino_existente_no_se_sobrescribe(tmp_path: Path) -> None:
    origen = _origen(tmp_path)
    destino = tmp_path / "respaldo.sqlite3"
    tienda = SqliteBackupStore(origen)

    primero = tienda.crear_respaldo(destino)
    primero.write_text("contenido anterior", encoding="utf-8")
    segundo = tienda.crear_respaldo(destino)

    assert segundo == tmp_path / "respaldo_1.sqlite3"
    assert primero.read_text(encoding="utf-8") == "contenido anterior"
    assert segundo.is_file()


def test_origen_inexistente_falla(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        SqliteBackupStore(tmp_path / "no-existe.sqlite3")


def test_destino_directorio_falla(tmp_path: Path) -> None:
    origen = _origen(tmp_path)
    destino = tmp_path / "carpeta"
    destino.mkdir()

    with pytest.raises(ValueError):
        SqliteBackupStore(origen).crear_respaldo(destino)


def test_fallo_backup_propaga_excepcion_y_limpia_archivos(tmp_path: Path) -> None:
    origen = tmp_path / "corrupto.sqlite3"
    origen.write_text("esto no es una base sqlite", encoding="utf-8")
    destino = tmp_path / "respaldo.sqlite3"

    with pytest.raises(sqlite3.DatabaseError):
        SqliteBackupStore(origen).crear_respaldo(destino)

    assert not destino.exists()
    assert list(tmp_path.glob(".respaldo-*.tmp")) == []
    assert sorted(ruta.name for ruta in tmp_path.iterdir()) == ["corrupto.sqlite3"]


def test_respaldo_exitoso_no_deja_temporales(tmp_path: Path) -> None:
    origen = _origen(tmp_path)
    destino = tmp_path / "respaldo.sqlite3"

    final = SqliteBackupStore(origen).crear_respaldo(destino)

    assert final == destino
    assert list(tmp_path.glob(".respaldo-*.tmp")) == []
