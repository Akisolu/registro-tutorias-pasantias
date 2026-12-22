"""Ventana Tkinter/ttk mínima de la aplicación de escritorio."""

from __future__ import annotations

import threading
import tkinter as tk
from dataclasses import dataclass
from pathlib import Path
from queue import Empty, Queue
from tkinter import filedialog, messagebox, ttk
from tkinter import font as tkfont
from typing import Callable, Dict, Literal, Optional, Sequence, Tuple, Union

from domain.normalizacion import componer_cedula, formatear_cedula
from domain.ports import ConsultaDocente, Docente
from registro_tutorias_pasantias.servicios import (
    ServicioAplicacion,
    _contar_pendientes,
)

_INTERVALO_AFTER_MS = 100


@dataclass(frozen=True)
class _EventoConsulta:
    docente: Optional[Docente]
    cedula: str
    resultados: Sequence[ConsultaDocente]


@dataclass(frozen=True)
class _EventoRespaldo:
    ruta_final: Path


@dataclass(frozen=True)
class _EventoError:
    operacion: str
    error: BaseException


_Evento = Union[_EventoConsulta, _EventoRespaldo, _EventoError]


def _describir_docente(docente: Optional[Docente], cedula: str) -> str:
    """Texto de la etiqueta del docente consultado; no consulta ni normaliza."""
    if docente is None:
        return f"Docente no encontrado para la cédula {formatear_cedula(cedula)}"
    return (
        f"Docente: {formatear_cedula(docente.cedula)} — "
        f"{docente.nombres} {docente.apellidos}"
    )


def _mensaje_sin_resultados(docente: Optional[Docente], cedula: str) -> str:
    """Mensaje de estado cuando el docente consultado no tiene registros."""
    if docente is None:
        return (
            "No se encontró docente registrado con la cédula "
            f"{formatear_cedula(cedula)}"
        )
    return f"Sin registros para la cédula {formatear_cedula(cedula)}"


class VentanaAplicacion(ttk.Frame):
    """Ventana mínima: consulta por docente y respaldo manual."""

    def __init__(self, master: tk.Tk, servicio: ServicioAplicacion) -> None:
        super().__init__(master, padding=16)
        self.pack(fill="both", expand=True)
        self._ventana = master
        self._servicio = servicio
        self._cola: Queue[_Evento] = Queue()
        self._en_curso = False

        self._ventana.protocol("WM_DELETE_WINDOW", self._solicitar_cierre)
        self._configure_styles()
        self._build_header()
        self._build_search_bar()
        self._build_teacher_banner()
        self._build_table()
        self._build_footer()

    def _configure_styles(self) -> None:
        style = ttk.Style(self)
        available = set(style.theme_names())
        for preferred in ("vista", "clam", "default"):
            if preferred in available:
                style.theme_use(preferred)
                break

        font_family = "Segoe UI" if "Segoe UI" in tkfont.families() else "TkDefaultFont"
        style.configure("Title.TLabel", font=(font_family, 15, "bold"))
        style.configure("Subtitle.TLabel", font=(font_family, 9), foreground="#4b5563")
        style.configure(
            "Teacher.TLabel",
            font=(font_family, 12, "bold"),
            foreground="#1f4e79",
        )
        style.configure("Muted.TLabel", font=(font_family, 8), foreground="#6b7280")
        style.configure("Card.TLabelframe", padding=12)
        style.configure("Treeview", rowheight=28, font=(font_family, 9))
        style.configure("Treeview.Heading", font=(font_family, 9, "bold"))

    def _build_header(self) -> None:
        header = ttk.Frame(self)
        header.pack(fill="x", pady=(0, 12))

        ttk.Label(
            header,
            text="Consulta consolidada de tutorías — Núcleo Turén",
            style="Title.TLabel",
        ).pack(anchor="w")
        ttk.Label(
            header,
            text=(
                "Acumulado por cédula del docente (sin distinguir rol). "
                "Resguardo manual; sin emisión de PDF."
            ),
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(2, 0))

    def _build_search_bar(self) -> None:
        box = ttk.Labelframe(self, text="Buscar docente", style="Card.TLabelframe")
        box.pack(fill="x", pady=(0, 12))

        ttk.Label(box, text="Cédula:").grid(row=0, column=0, padx=(0, 8), sticky="w")

        self.prefijo_var = tk.StringVar(master=self, value="V")
        self._combo_prefijo = ttk.Combobox(
            box,
            textvariable=self.prefijo_var,
            values=("V", "E"),
            state="readonly",
            width=3,
        )
        self._combo_prefijo.grid(row=0, column=1, padx=(0, 4), sticky="w")

        self.cedula_var = tk.StringVar(master=self)
        self._entry_cedula = ttk.Entry(box, textvariable=self.cedula_var, width=20)
        self._entry_cedula.grid(row=0, column=2, padx=(0, 8), sticky="w")
        self._entry_cedula.bind("<Return>", lambda _evento: self.consultar())

        self._btn_consultar = ttk.Button(box, text="Consultar", command=self.consultar)
        self._btn_consultar.grid(row=0, column=3, padx=(0, 6))

        self._btn_limpiar = ttk.Button(box, text="Limpiar", command=self.limpiar)
        self._btn_limpiar.grid(row=0, column=4)

        self.docente_var = tk.StringVar(master=self, value="Docente: sin consulta")
        self.status_var = tk.StringVar(master=self, value="Listo")
        ttk.Label(
            box,
            textvariable=self.status_var,
            style="Subtitle.TLabel",
        ).grid(row=1, column=0, columnspan=5, pady=(8, 0), sticky="w")

    def _build_teacher_banner(self) -> None:
        banner = ttk.Frame(self, padding=(8, 4))
        banner.pack(fill="x", pady=(0, 4))
        ttk.Label(
            banner,
            textvariable=self.docente_var,
            style="Teacher.TLabel",
            anchor="center",
            padding=(8, 6),
        ).pack(fill="x")

    def _build_table(self) -> None:
        container = ttk.Frame(self)
        container.pack(fill="both", expand=True)

        columns = ("estudiante", "cedula", "titulo", "periodo")
        self.tree = ttk.Treeview(
            container, columns=columns, show="headings", selectmode="browse"
        )

        headings: Dict[str, Tuple[str, int, Literal["w", "center"]]] = {
            "estudiante": ("Nombre del estudiante", 220, "w"),
            "cedula": ("Cédula", 120, "center"),
            "titulo": ("Título del informe", 340, "w"),
            "periodo": ("Periodo académico", 140, "center"),
        }
        for columna, (texto, ancho, alineacion) in headings.items():
            self.tree.heading(columna, text=texto)
            self.tree.column(columna, width=ancho, anchor=alineacion)

        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _build_footer(self) -> None:
        footer = ttk.Frame(self)
        footer.pack(fill="x", pady=(12, 0))

        ttk.Label(
            footer,
            text="Solo consulta (sin PDF ni constancias)",
            style="Muted.TLabel",
        ).pack(side="left")

        self._btn_respaldo = ttk.Button(
            footer, text="Crear respaldo…", command=self.crear_respaldo
        )
        self._btn_respaldo.pack(side="right")

    def _establecer_controles(self, habilitados: bool) -> None:
        estado = "normal" if habilitados else "disabled"
        self._combo_prefijo.configure(state="readonly" if habilitados else "disabled")
        self._entry_cedula.configure(state=estado)
        self._btn_consultar.configure(state=estado)
        self._btn_limpiar.configure(state=estado)
        self._btn_respaldo.configure(state=estado)

    def consultar(self) -> None:
        if self._en_curso:
            return
        try:
            cedula = componer_cedula(self.prefijo_var.get(), self.cedula_var.get())
        except (TypeError, ValueError) as exc:
            self._mostrar_error(f"Cédula inválida: {exc}")
            return
        servicio = self._servicio

        def tarea() -> _EventoConsulta:
            docente = servicio.consultar_docente_por_cedula(cedula)
            resultados = servicio.consultar_por_cedula_docente(cedula)
            return _EventoConsulta(
                docente=docente, cedula=cedula, resultados=resultados
            )

        self._iniciar_tarea("consulta", "Consultando…", tarea)

    def crear_respaldo(self) -> None:
        if self._en_curso:
            return
        ruta_texto = filedialog.asksaveasfilename(
            parent=self,
            title="Guardar respaldo",
            defaultextension=".sqlite3",
            initialfile="respaldo_registro_tutorias.sqlite3",
            confirmoverwrite=False,
            filetypes=[
                ("Base de datos SQLite", "*.sqlite3"),
                ("Todos los archivos", "*.*"),
            ],
        )
        if ruta_texto == "":
            return
        if not isinstance(ruta_texto, str):
            self._mostrar_error(
                f"El diálogo de guardado devolvió un valor no textual: {ruta_texto!r}"
            )
            return
        destino = Path(ruta_texto)
        servicio = self._servicio
        self._iniciar_tarea(
            "respaldo",
            "Creando respaldo…",
            lambda: _EventoRespaldo(ruta_final=servicio.crear_respaldo(destino)),
        )

    def limpiar(self) -> None:
        if self._en_curso:
            return
        self.cedula_var.set("")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.docente_var.set("Docente: sin consulta")
        self.status_var.set("Listo")

    def _iniciar_tarea(
        self,
        operacion: str,
        texto_estado: str,
        tarea: Callable[[], _Evento],
    ) -> None:
        if self._en_curso:
            return
        self._en_curso = True
        self._establecer_controles(False)
        self.status_var.set(texto_estado)

        def ejecutar() -> None:
            try:
                evento = tarea()
            except BaseException as exc:
                self._cola.put(_EventoError(operacion=operacion, error=exc))
            else:
                self._cola.put(evento)

        hilo = threading.Thread(target=ejecutar, daemon=True)
        try:
            hilo.start()
        except BaseException as exc:
            self._en_curso = False
            self._establecer_controles(True)
            self._mostrar_error(
                f"No se pudo iniciar la operación de {operacion}: "
                f"{type(exc).__name__}: {exc}"
            )
            return
        self.after(_INTERVALO_AFTER_MS, self._procesar_cola)

    def _procesar_cola(self) -> None:
        try:
            evento = self._cola.get_nowait()
        except Empty:
            self.after(_INTERVALO_AFTER_MS, self._procesar_cola)
            return
        except BaseException as exc:
            self._recuperar_error(exc, "al leer la cola de resultados")
            return
        try:
            self._manejar_resultado(evento)
        except BaseException as exc:
            self._recuperar_error(exc, "al manejar el resultado")

    def _recuperar_error(self, exc: BaseException, contexto: str) -> None:
        self._en_curso = False
        self._establecer_controles(True)
        self._mostrar_error(f"Error {contexto}: {type(exc).__name__}: {exc}")

    def _manejar_resultado(self, evento: _Evento) -> None:
        self._en_curso = False
        self._establecer_controles(True)

        if isinstance(evento, _EventoError):
            self._mostrar_error(
                f"No se pudo completar {evento.operacion}: "
                f"{type(evento.error).__name__}: {evento.error}"
            )
            return
        if isinstance(evento, _EventoConsulta):
            self._mostrar_resultados(evento.docente, evento.cedula, evento.resultados)
            return
        if isinstance(evento, _EventoRespaldo):
            self.status_var.set(f"Respaldo creado: {evento.ruta_final}")
            messagebox.showinfo(
                "Respaldo completado",
                f"Respaldo creado en:\n{evento.ruta_final}",
                parent=self,
            )
            return
        raise RuntimeError(f"evento de tarea desconocido: {evento!r}")

    def _mostrar_error(self, mensaje: str) -> None:
        self.status_var.set(mensaje)
        messagebox.showerror("Error", mensaje, parent=self)

    def _mostrar_resultados(
        self,
        docente: Optional[Docente],
        cedula: str,
        resultados: Sequence[ConsultaDocente],
    ) -> None:
        self.docente_var.set(_describir_docente(docente, cedula))
        filas = [
            (
                fila.nombre_estudiante,
                formatear_cedula(fila.cedula_estudiante),
                fila.titulo_informe,
                fila.periodo,
            )
            for fila in resultados
        ]
        total = len(filas)
        pendientes = _contar_pendientes(resultados)

        for item in self.tree.get_children():
            self.tree.delete(item)
        for valores in filas:
            self.tree.insert("", "end", values=valores)

        if total == 0:
            self.status_var.set(_mensaje_sin_resultados(docente, cedula))
            return
        if pendientes > 0:
            self.status_var.set(
                f"{total} registro(s) acumulado(s) · {pendientes} pendiente(s)"
            )
        else:
            self.status_var.set(f"{total} registro(s) acumulado(s)")

    def _solicitar_cierre(self) -> None:
        if self._en_curso:
            messagebox.showwarning(
                "Operación en curso",
                "Espere a que termine la operación antes de cerrar la ventana.",
                parent=self,
            )
            return
        self._ventana.destroy()
