"""Respaldos SQLite consistentes que devuelven la ruta final usada."""

from __future__ import annotations

import os
import sqlite3
import tempfile
from contextlib import closing, suppress
from pathlib import Path
from typing import Optional
from urllib.parse import urlencode, urlsplit, urlunsplit

from domain.ports import BackupStore


class SqliteBackupStore(BackupStore):
    """Copia la base con la API de respaldo de SQLite, no con ``copyfile``.

    La copia se construye en un archivo temporal del mismo directorio y se
    coloca en su destino con ``os.replace``. El destino se reserva de forma
    atómica con ``O_CREAT | O_EXCL``; si ya existe, se elige un sufijo
    numérico y se devuelve esa ruta final; nunca se sobrescribe silenciosamente
    un respaldo anterior.
    """

    def __init__(self, origen: Path) -> None:
        if not isinstance(origen, Path):
            raise TypeError("origen debe ser pathlib.Path")
        if not origen.is_file():
            raise ValueError(f"origen no es un archivo: {origen}")
        self.origen = origen

    @staticmethod
    def _uri_solo_lectura(ruta: Path) -> str:
        """Construye la URI con ``urlsplit``/``urlencode``/``urlunsplit``.

        ``as_uri()`` ya codifica caracteres especiales del nombre de archivo
        (``%``, espacios, ``#``, ``?``); el query ``mode=ro`` se añade como
        componente estructurado y codificado, sin concatenar texto en la URI.
        """
        partes = urlsplit(ruta.resolve().as_uri())
        consulta = urlencode({"mode": "ro"})
        return urlunsplit((partes.scheme, partes.netloc, partes.path, consulta, ""))

    @staticmethod
    def _reservar_destino(destino: Path) -> Path:
        """Reserva atómicamente el primer nombre libre con ``O_EXCL``."""
        for numero in range(1000):
            if numero == 0:
                candidata = destino
            else:
                candidata = destino.with_name(
                    f"{destino.stem}_{numero}{destino.suffix}"
                )
            try:
                descriptor = os.open(
                    candidata, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o666
                )
            except FileExistsError:
                continue
            os.close(descriptor)
            return candidata
        raise RuntimeError("no se encontró un nombre libre para el respaldo")

    def crear_respaldo(self, destino: Path) -> Path:
        if not isinstance(destino, Path):
            raise TypeError("destino debe ser pathlib.Path")
        if destino.is_dir():
            raise ValueError(f"destino es un directorio, no un archivo: {destino}")
        destino.parent.mkdir(parents=True, exist_ok=True)
        final = self._reservar_destino(destino)

        nombre_temporal: Optional[str] = None
        try:
            descriptor, nombre_temporal = tempfile.mkstemp(
                prefix=".respaldo-", suffix=".tmp", dir=str(final.parent)
            )
            os.close(descriptor)
            # Cierre explícito de ambas conexiones, también si backup() falla,
            # antes de mover el temporal al destino final.
            with closing(
                sqlite3.connect(self._uri_solo_lectura(self.origen), uri=True)
            ) as fuente:
                with closing(sqlite3.connect(nombre_temporal)) as copia:
                    fuente.backup(copia)
            os.replace(nombre_temporal, final)
        except BaseException:
            if nombre_temporal is not None:
                with suppress(OSError):
                    os.unlink(nombre_temporal)
            with suppress(OSError):
                os.unlink(final)
            raise
        return final
