"""Normalización pura de cédulas y RIF venezolanos.

La forma canónica es prefijo en mayúscula seguido de dígitos sin separadores
(por ejemplo, ``V12345678``). El formateo visual (``V-12.345.678``) se ofrece
como función pura en este módulo para que la UI no duplique reglas. No se
valida el dígito de control del RIF: el esquema conserva valores históricos y
la revisión queda en el departamento.
"""

from typing import Tuple

_SEPARADORES: Tuple[str, ...] = (" ", ".", "-")
_PREFIXOS_CEDULA: Tuple[str, ...] = ("V", "E")
_PREFIXOS_RIF: Tuple[str, ...] = ("J", "G", "V", "E", "P")


def _normalizar(valor: object, prefijos: Tuple[str, ...], nombre: str) -> str:
    if not isinstance(valor, str):
        raise TypeError(f"{nombre} debe ser str; se recibió {type(valor).__name__}")
    texto = valor.strip()
    if not texto:
        raise ValueError(f"{nombre} está vacío")
    prefijo = texto[0].upper()
    if prefijo not in prefijos:
        raise ValueError(
            f"{nombre} tiene prefijo {texto[0]!r}; se esperaba uno de {prefijos}"
        )
    digitos = []
    for caracter in texto[1:]:
        if caracter in _SEPARADORES:
            continue
        if caracter < "0" or caracter > "9":
            raise ValueError(f"{nombre} contiene el carácter {caracter!r}")
        digitos.append(caracter)
    if not digitos:
        raise ValueError(f"{nombre} no contiene dígitos")
    return prefijo + "".join(digitos)


def normalizar_cedula(valor: object) -> str:
    """Devuelve la cédula canónica; falla con error claro si no es válida."""
    return _normalizar(valor, _PREFIXOS_CEDULA, "cédula")


def componer_cedula(prefijo: object, numero: object) -> str:
    """Compone prefijo seleccionado y número escrito por el usuario.

    Si ``numero`` ya trae un prefijo V/E, debe coincidir con ``prefijo``.
    La validación de dígitos y separadores se delega en ``normalizar_cedula``.
    """
    if not isinstance(prefijo, str):
        raise TypeError(f"prefijo debe ser str; se recibió {type(prefijo).__name__}")
    if prefijo not in _PREFIXOS_CEDULA:
        raise ValueError(
            f"prefijo {prefijo!r} inválido; se esperaba uno de {_PREFIXOS_CEDULA}"
        )
    if not isinstance(numero, str):
        raise TypeError(
            f"número de cédula debe ser str; se recibió {type(numero).__name__}"
        )
    texto = numero.strip()
    if not texto:
        raise ValueError("número de cédula está vacío")
    primero = texto[0].upper()
    if primero in _PREFIXOS_CEDULA:
        if primero != prefijo:
            raise ValueError(
                f"el número trae prefijo {primero!r}, pero el prefijo "
                f"seleccionado es {prefijo!r}; use uno solo"
            )
        return normalizar_cedula(texto)
    return normalizar_cedula(prefijo + texto)


def formatear_cedula(valor: object) -> str:
    """Devuelve la cédula canónica con separadores visuales (``V-12.345.678``)."""
    canonica = normalizar_cedula(valor)
    prefijo = canonica[0]
    digitos = canonica[1:]
    grupos = []
    while len(digitos) > 3:
        grupos.append(digitos[-3:])
        digitos = digitos[:-3]
    grupos.append(digitos)
    return f"{prefijo}-{'.'.join(reversed(grupos))}"


def normalizar_rif(valor: object) -> str:
    """Devuelve el RIF canónico; falla con error claro si no es válido."""
    return _normalizar(valor, _PREFIXOS_RIF, "RIF")
