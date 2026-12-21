"""Respaldos SQLite consistentes que devuelven la ruta final usada."""

from __future__ import annotations

import os
import sqlite3
import tempfile
from contextlib import ExitStack, closing
from pathlib import Path
from urllib.parse import urlsplit

from domain.ports import BackupStore


class SqliteBackupStore(BackupStore):
    """Copia la base con la API de respaldo de SQLite, no con ``copyfile``.

    La copia se construye en un archivo temporal del mismo directorio y se
    coloca en su destino con ``os.replace``. Si el destino ya existe, se elige
    un sufijo numérico y se devuelve esa ruta final; nunca se sobrescribe
    silenciosamente un respaldo anterior.
    """

    def __init__(self, origen: Path) -> None:
        if not isinstance(origen, Path):
            raise TypeError("origen debe ser pathlib.Path")
        if not origen.is_file():
            raise ValueError(f"origen no es un archivo: {origen}")
        self.origen = origen

    @staticmethod
    def _uri_solo_lectura(ruta: Path) -> str:
        """Construye la URI con ``urlsplit`` y ``geturl``, sin concatenar.

        ``as_uri()`` ya codifica caracteres especiales del nombre de archivo;
        el query ``mode=ro`` se añade como componente estructurado, de modo
        que un ``?``, ``#`` o ``%`` en la ruta no puede alterarlo.
        """
        partes = urlsplit(ruta.resolve().as_uri())
        return partes._replace(query="mode=ro", fragment="").geturl()

    @staticmethod
    def _ruta_libre(destino: Path) -> Path:
        if not destino.exists():
            return destino
        for numero in range(1, 1000):
            candidata = destino.with_name(f"{destino.stem}_{numero}{destino.suffix}")
            if not candidata.exists():
                return candidata
        raise RuntimeError("no se encontró un nombre libre para el respaldo")

    def crear_respaldo(self, destino: Path) -> Path:
        if not isinstance(destino, Path):
            raise TypeError("destino debe ser pathlib.Path")
        destino.parent.mkdir(parents=True, exist_ok=True)
        final = self._ruta_libre(destino)

        descriptor, nombre_temporal = tempfile.mkstemp(
            prefix=".respaldo-", suffix=".tmp", dir=str(final.parent)
        )
        os.close(descriptor)
        try:
            # Las dos conexiones se cierran al salir de este bloque, antes de
            # mover el archivo: ninguna operación queda pendiente sobre él.
            with ExitStack() as recursos:
                fuente = recursos.enter_context(
                    closing(
                        sqlite3.connect(self._uri_solo_lectura(self.origen), uri=True)
                    )
                )
                copia = recursos.enter_context(
                    closing(sqlite3.connect(nombre_temporal))
                )
                fuente.backup(copia)
            os.replace(nombre_temporal, final)
        except BaseException:
            if os.path.exists(nombre_temporal):
                os.remove(nombre_temporal)
            raise
        return final
