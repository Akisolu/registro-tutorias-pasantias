"""Pruebas headless de la presentación de la ventana (sin crear ``tk.Tk``)."""

from __future__ import annotations

from domain.ports import Docente
from registro_tutorias_pasantias.ui_ventana import (
    _describir_docente,
    _mensaje_sin_resultados,
)


def test_describir_docente_encontrado() -> None:
    docente = Docente(cedula="E1234567", nombres="Luis", apellidos="Gómez")
    assert (
        _describir_docente(docente, "e-1.234.567")
        == "Docente: E-1.234.567 — Luis Gómez"
    )


def test_describir_docente_no_encontrado() -> None:
    assert (
        _describir_docente(None, "V-12.345.678")
        == "Docente no encontrado para la cédula V-12.345.678"
    )


def test_mensaje_sin_resultados_con_docente() -> None:
    docente = Docente(cedula="E1234567", nombres="Luis", apellidos="Gómez")
    assert (
        _mensaje_sin_resultados(docente, "E-1.234.567")
        == "Sin registros para la cédula E-1.234.567"
    )


def test_mensaje_sin_resultados_sin_docente() -> None:
    assert (
        _mensaje_sin_resultados(None, "V-12.345.678")
        == "No se encontró docente registrado con la cédula V-12.345.678"
    )
