"""Pruebas de resolución de rutas de configuración de la aplicación."""

from __future__ import annotations

from pathlib import Path

import pytest

from registro_tutorias_pasantias.config import (
    _directorio_base,
    resolver_ruta_db,
    resolver_ruta_esquema,
)

ESQUEMA = Path(__file__).resolve().parents[1] / "schema.sql"


def test_resolver_ruta_db_desde_entorno(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    ruta = tmp_path / "base.sqlite3"
    monkeypatch.setenv("REGISTRO_TUTORIAS_DB", str(ruta))

    assert resolver_ruta_db() == ruta


def test_resolver_ruta_db_vacia_falla(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("REGISTRO_TUTORIAS_DB", "")

    with pytest.raises(ValueError):
        resolver_ruta_db()


@pytest.mark.parametrize("valor", [" base.sqlite3", "base.sqlite3 ", " base.sqlite3 "])
def test_resolver_ruta_db_con_espacios_extremos_falla(
    monkeypatch: pytest.MonkeyPatch, valor: str
) -> None:
    monkeypatch.setenv("REGISTRO_TUTORIAS_DB", valor)

    with pytest.raises(ValueError):
        resolver_ruta_db()


def test_resolver_ruta_db_por_defecto(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("REGISTRO_TUTORIAS_DB", raising=False)

    assert resolver_ruta_db() == (
        _directorio_base() / "datos" / "registro_tutorias.sqlite3"
    )


def test_resolver_ruta_esquema_por_defecto(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("REGISTRO_TUTORIAS_ESQUEMA", raising=False)

    ruta = resolver_ruta_esquema()

    assert ruta == _directorio_base() / "schema.sql"
    assert ruta.is_file()


def test_resolver_ruta_esquema_desde_entorno(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("REGISTRO_TUTORIAS_ESQUEMA", str(ESQUEMA))

    assert resolver_ruta_esquema() == ESQUEMA


@pytest.mark.parametrize("valor", ["", "   ", " schema.sql", "schema.sql "])
def test_resolver_ruta_esquema_entorno_invalido_falla(
    monkeypatch: pytest.MonkeyPatch, valor: str
) -> None:
    monkeypatch.setenv("REGISTRO_TUTORIAS_ESQUEMA", valor)

    with pytest.raises(ValueError):
        resolver_ruta_esquema()


def test_resolver_ruta_esquema_inexistente_falla(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        resolver_ruta_esquema(tmp_path / "no-existe.sql")
