"""Entrypoint y reexportaciones de compatibilidad de la aplicación."""

from __future__ import annotations

import sqlite3
import sys
import tkinter as tk

from registro_tutorias_pasantias.composition import (
    _OBJETOS_ESQUEMA_REQUERIDOS,
    ComponentesApp,
    _validar_base_existente,
    componer_aplicacion,
)
from registro_tutorias_pasantias.config import (
    VARIABLE_ENTORNO_DB,
    VARIABLE_ENTORNO_ESQUEMA,
    _directorio_base,
    _ruta_desde_entorno,
    resolver_ruta_db,
    resolver_ruta_esquema,
)
from registro_tutorias_pasantias.servicios import (
    _ESTADOS_RESPALDO_VALIDOS,
    ServicioAplicacion,
    _contar_pendientes,
)
from registro_tutorias_pasantias.ui_ventana import VentanaAplicacion

__all__ = [
    "ComponentesApp",
    "ServicioAplicacion",
    "VARIABLE_ENTORNO_DB",
    "VARIABLE_ENTORNO_ESQUEMA",
    "VentanaAplicacion",
    "_ESTADOS_RESPALDO_VALIDOS",
    "_OBJETOS_ESQUEMA_REQUERIDOS",
    "_contar_pendientes",
    "_directorio_base",
    "_ruta_desde_entorno",
    "_validar_base_existente",
    "componer_aplicacion",
    "main",
    "resolver_ruta_db",
    "resolver_ruta_esquema",
]


def main() -> None:
    """Compone la aplicación y abre la ventana principal."""
    try:
        componentes = componer_aplicacion()
    except (OSError, ValueError, sqlite3.Error) as exc:
        print(f"Error al iniciar la aplicación: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
    root = tk.Tk()
    root.title("Tutorías de Pasantías — Núcleo Turén")
    root.geometry("900x480")
    root.minsize(740, 360)

    VentanaAplicacion(root, componentes.servicio)
    root.mainloop()
