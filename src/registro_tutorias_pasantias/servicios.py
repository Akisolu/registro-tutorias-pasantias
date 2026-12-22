"""Servicio de aplicación y validación de estados de respaldo."""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence, Tuple

from domain.ports import BackupStore, CasoRepository, ConsultaDocente, Docente

_ESTADOS_RESPALDO_VALIDOS: Tuple[str, ...] = ("Respaldado", "Pendiente")


class ServicioAplicacion:
    """Servicio delgado que delega en repositorio y almacén de respaldos."""

    def __init__(self, repositorio: CasoRepository, backup_store: BackupStore) -> None:
        self.repositorio = repositorio
        self.backup_store = backup_store

    def consultar_por_cedula_docente(self, cedula: str) -> Sequence[ConsultaDocente]:
        return self.repositorio.consultar_por_cedula_docente(cedula)

    def consultar_docente_por_cedula(self, cedula: str) -> Optional[Docente]:
        return self.repositorio.consultar_docente_por_cedula(cedula)

    def crear_respaldo(self, destino: Path) -> Path:
        return self.backup_store.crear_respaldo(destino)


def _contar_pendientes(resultados: Sequence[ConsultaDocente]) -> int:
    pendientes = 0
    for fila in resultados:
        if fila.estado_respaldo not in _ESTADOS_RESPALDO_VALIDOS:
            raise ValueError(
                f"estado_respaldo desconocido: {fila.estado_respaldo!r}; "
                f"se esperaba uno de {_ESTADOS_RESPALDO_VALIDOS}"
            )
        if fila.estado_respaldo == "Pendiente":
            pendientes += 1
    return pendientes
