"""Contratos de la normalización compartida por UI e importador."""

from typing import Type

import pytest

from domain.normalizacion import (
    componer_cedula,
    formatear_cedula,
    normalizar_cedula,
    normalizar_rif,
)


@pytest.mark.parametrize(
    "entrada,esperado",
    [
        ("V-12.345.678", "V12345678"),
        (" v12345678 ", "V12345678"),
        ("e-8.765.432", "E8765432"),
        ("V 1.2-3", "V123"),
    ],
)
def test_normalizar_cedula(entrada: str, esperado: str) -> None:
    assert normalizar_cedula(entrada) == esperado


@pytest.mark.parametrize("entrada", ["", "   ", "X12345678", "V12A45", 123, None])
def test_cedula_invalida_falla_con_error_claro(entrada: object) -> None:
    with pytest.raises((ValueError, TypeError)):
        normalizar_cedula(entrada)


@pytest.mark.parametrize(
    "prefijo,numero,esperado",
    [
        ("V", "12345678", "V12345678"),
        ("E", " 12.345.678 ", "E12345678"),
        ("V", "v-12.345.678", "V12345678"),
        ("E", "E-8.765.432", "E8765432"),
    ],
)
def test_componer_cedula_valida(prefijo: str, numero: str, esperado: str) -> None:
    assert componer_cedula(prefijo, numero) == esperado


@pytest.mark.parametrize(
    "prefijo,numero,tipo_error,fragmento",
    [
        ("X", "12345678", ValueError, "prefijo"),
        ("v", "12345678", ValueError, "prefijo"),
        ("", "12345678", ValueError, "prefijo"),
        (None, "12345678", TypeError, "debe ser str"),
        (1, "12345678", TypeError, "debe ser str"),
        ("V", "", ValueError, "vacío"),
        ("V", "   ", ValueError, "vacío"),
        ("V", "V", ValueError, "no contiene dígitos"),
        ("V", None, TypeError, "debe ser str"),
        ("V", 12345678, TypeError, "debe ser str"),
        ("V", "V12A45", ValueError, "carácter"),
        ("V", "X12345678", ValueError, "carácter"),
        ("V", "E-12345678", ValueError, "use uno solo"),
        ("E", "v-12345678", ValueError, "use uno solo"),
    ],
)
def test_componer_cedula_invalida_falla_con_error_claro(
    prefijo: object,
    numero: object,
    tipo_error: Type[BaseException],
    fragmento: str,
) -> None:
    with pytest.raises(tipo_error, match=fragmento):
        componer_cedula(prefijo, numero)


@pytest.mark.parametrize(
    "entrada,esperado",
    [
        ("V12345678", "V-12.345.678"),
        (" v-12345678 ", "V-12.345.678"),
        ("E-8.765.432", "E-8.765.432"),
        ("V123", "V-123"),
        ("E1", "E-1"),
    ],
)
def test_formatear_cedula(entrada: str, esperado: str) -> None:
    assert formatear_cedula(entrada) == esperado


@pytest.mark.parametrize("entrada", ["", "   ", "X12345678", 123, None])
def test_formatear_cedula_invalida_falla(entrada: object) -> None:
    with pytest.raises((ValueError, TypeError)):
        formatear_cedula(entrada)


@pytest.mark.parametrize(
    "entrada,esperado",
    [
        ("j-12345678-9", "J123456789"),
        ("G-4.444.444-1", "G44444441"),
        ("v123456789", "V123456789"),
    ],
)
def test_normalizar_rif(entrada: str, esperado: str) -> None:
    assert normalizar_rif(entrada) == esperado


@pytest.mark.parametrize("entrada", ["", "J12A45", "123456789", 5])
def test_rif_invalido_falla_con_error_claro(entrada: object) -> None:
    with pytest.raises((ValueError, TypeError)):
        normalizar_rif(entrada)
