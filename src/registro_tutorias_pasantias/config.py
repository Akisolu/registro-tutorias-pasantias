"""Resolución de rutas de configuración de la aplicación."""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Optional

VARIABLE_ENTORNO_DB = "REGISTRO_TUTORIAS_DB"
VARIABLE_ENTORNO_ESQUEMA = "REGISTRO_TUTORIAS_ESQUEMA"


def _directorio_base() -> Path:
    """Raíz estable de la app, también cuando se empaqueta congelada."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parents[2]


def _ruta_desde_entorno(nombre: str) -> Optional[str]:
    valor = os.environ.get(nombre)
    if valor is None:
        return None
    if not valor.strip():
        raise ValueError(
            f"{nombre} está definida pero vacía o solo tiene espacios; "
            "indique una ruta o elimine la variable"
        )
    if valor != valor.strip():
        raise ValueError(f"{nombre} tiene espacios al inicio o al final: {valor!r}")
    return valor


def resolver_ruta_db(ruta_db: Optional[Path] = None) -> Path:
    """Resuelve la ruta local de la base SQLite sin normalizar el valor."""
    if ruta_db is not None:
        if not isinstance(ruta_db, Path):
            raise TypeError("ruta_db debe ser pathlib.Path o None")
        return ruta_db
    valor_entorno = _ruta_desde_entorno(VARIABLE_ENTORNO_DB)
    if valor_entorno is None:
        return _directorio_base() / "datos" / "registro_tutorias.sqlite3"
    return Path(valor_entorno)


def resolver_ruta_esquema(ruta_esquema: Optional[Path] = None) -> Path:
    """Devuelve el esquema explícito, de entorno o el ``schema.sql`` base."""
    if ruta_esquema is not None:
        if not isinstance(ruta_esquema, Path):
            raise TypeError("ruta_esquema debe ser pathlib.Path o None")
        ruta = ruta_esquema
    else:
        valor_entorno = _ruta_desde_entorno(VARIABLE_ENTORNO_ESQUEMA)
        if valor_entorno is None:
            ruta = _directorio_base() / "schema.sql"
        else:
            ruta = Path(valor_entorno)
    if not ruta.is_file():
        raise FileNotFoundError(f"no se encontró el esquema SQL en {ruta}")
    return ruta
