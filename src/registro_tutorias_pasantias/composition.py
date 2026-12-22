"""Composición de dependencias de la aplicación."""

from __future__ import annotations

import sqlite3
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple

from infrastructure.backup_store import SqliteBackupStore
from infrastructure.excel_reader import OpenpyxlExcelReader
from infrastructure.sqlite_caso_repository import SqliteCasoRepository
from registro_tutorias_pasantias.config import (
    resolver_ruta_db,
    resolver_ruta_esquema,
)
from registro_tutorias_pasantias.servicios import ServicioAplicacion

_OBJETOS_ESQUEMA_REQUERIDOS: Tuple[str, ...] = (
    "casos_pasantia",
    "caso_tutores",
    "v_consulta_docente",
)


@dataclass(frozen=True)
class ComponentesApp:
    ruta_db: Path
    repositorio: SqliteCasoRepository
    excel_reader: OpenpyxlExcelReader
    backup_store: SqliteBackupStore
    servicio: ServicioAplicacion


def _validar_base_existente(ruta: Path) -> None:
    try:
        with closing(sqlite3.connect(ruta)) as conn:
            filas = conn.execute(
                "SELECT name FROM sqlite_master WHERE type IN ('table', 'view')"
            ).fetchall()
    except sqlite3.Error as exc:
        raise ValueError(
            "la base de datos existente no es SQLite válida o está corrupta: "
            f"{ruta} ({exc})"
        ) from exc

    nombres = set()
    for fila in filas:
        nombre = fila[0]
        if not isinstance(nombre, str):
            raise ValueError(
                f"sqlite_master devolvió un nombre no textual en {ruta}: {nombre!r}"
            )
        nombres.add(nombre)
    faltantes = [
        objeto for objeto in _OBJETOS_ESQUEMA_REQUERIDOS if objeto not in nombres
    ]
    if faltantes:
        raise ValueError(
            f"la base de datos existente en {ruta} no tiene el esquema esperado; "
            f"faltan: {', '.join(faltantes)}"
        )


def componer_aplicacion(
    ruta_db: Optional[Path] = None,
    ruta_esquema: Optional[Path] = None,
) -> ComponentesApp:
    """Inicializa la base solo si no existe y compone las dependencias."""
    ruta = resolver_ruta_db(ruta_db)
    if ruta.exists():
        if not ruta.is_file():
            raise ValueError(
                f"la ruta de la base de datos existe pero no es un archivo: {ruta}"
            )
        _validar_base_existente(ruta)
        repositorio = SqliteCasoRepository(ruta)
    else:
        esquema = resolver_ruta_esquema(ruta_esquema)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        repositorio = SqliteCasoRepository(ruta, esquema=esquema)

    excel_reader = OpenpyxlExcelReader()
    backup_store = SqliteBackupStore(ruta)
    servicio = ServicioAplicacion(repositorio, backup_store)
    return ComponentesApp(
        ruta_db=ruta,
        repositorio=repositorio,
        excel_reader=excel_reader,
        backup_store=backup_store,
        servicio=servicio,
    )
