"""Puebla una base SQLite con datos ficticios para probar la aplicación.

Uso:
    uv run python scripts/poblar_demo.py [--db RUTA] [--esquema RUTA] [--sobrescribir]

Sin ``--db`` usa la misma base por defecto que la aplicación (o
``REGISTRO_TUTORIAS_DB``). Nunca reemplaza una base existente sin
``--sobrescribir``.
"""

from __future__ import annotations

import argparse
import sqlite3
import sys
from pathlib import Path
from typing import Optional, Sequence

from registro_tutorias_pasantias.datos_demo import (
    formatear_resumen,
    poblar_base_demo,
)


def _ruta_argumento(valor: str) -> Path:
    if valor == "" or valor != valor.strip():
        raise argparse.ArgumentTypeError(
            f"la ruta está vacía o tiene espacios al inicio o al final: {valor!r}"
        )
    return Path(valor)


def _crear_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Puebla una base SQLite con datos ficticios deterministas para "
            "probar la aplicación (no sobrescribe sin --sobrescribir)."
        )
    )
    parser.add_argument(
        "--db",
        type=_ruta_argumento,
        default=None,
        metavar="RUTA",
        help="ruta de la base SQLite destino (por defecto, la de la app)",
    )
    parser.add_argument(
        "--esquema",
        type=_ruta_argumento,
        default=None,
        metavar="RUTA",
        help="ruta de schema.sql (por defecto, la de la app)",
    )
    parser.add_argument(
        "--sobrescribir",
        action="store_true",
        help="reemplaza la base destino si ya existe",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = _crear_parser()
    argumentos = parser.parse_args(argv)
    try:
        resumen = poblar_base_demo(
            ruta_db=argumentos.db,
            ruta_esquema=argumentos.esquema,
            sobrescribir=argumentos.sobrescribir,
        )
    except (OSError, ValueError, sqlite3.Error) as exc:
        print(f"Error al poblar la base demo: {exc}", file=sys.stderr)
        return 1
    print(formatear_resumen(resumen))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
