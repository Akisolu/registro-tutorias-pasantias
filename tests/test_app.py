"""Pruebas del entrypoint y de las reexportaciones de compatibilidad de la app."""

from __future__ import annotations

import pytest

import registro_tutorias_pasantias.app as app_module
from registro_tutorias_pasantias.app import main
from registro_tutorias_pasantias.composition import (
    ComponentesApp,
    componer_aplicacion,
)
from registro_tutorias_pasantias.config import (
    _directorio_base,
    resolver_ruta_db,
    resolver_ruta_esquema,
)
from registro_tutorias_pasantias.servicios import (
    ServicioAplicacion,
    _contar_pendientes,
)


def test_app_reexporta_api_esperada() -> None:
    esperados = {
        "ComponentesApp": ComponentesApp,
        "ServicioAplicacion": ServicioAplicacion,
        "_contar_pendientes": _contar_pendientes,
        "_directorio_base": _directorio_base,
        "componer_aplicacion": componer_aplicacion,
        "resolver_ruta_db": resolver_ruta_db,
        "resolver_ruta_esquema": resolver_ruta_esquema,
        "main": main,
    }
    for nombre, objeto in esperados.items():
        assert getattr(app_module, nombre) is objeto


def test_main_reporta_error_de_composicion(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fallar() -> ComponentesApp:
        raise ValueError("base inválida")

    monkeypatch.setattr("registro_tutorias_pasantias.app.componer_aplicacion", fallar)

    with pytest.raises(SystemExit) as excinfo:
        main()
    assert excinfo.value.code == 1
    assert "base inválida" in capsys.readouterr().err
