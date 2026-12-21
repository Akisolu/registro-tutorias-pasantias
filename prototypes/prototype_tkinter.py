import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox, ttk
from typing import Dict, Literal, Tuple

# Datos de prueba (en producción vienen de SQLite / vista consolidada)
SAMPLE_RECORDS = {
    "12345678": [
        (
            "Ana Pérez",
            "24111222",
            "Sistema de control de inventarios",
            "II-2025",
            "Respaldado",
        ),
        (
            "Carlos Rojas",
            "25333444",
            "Protocolo de atención primaria",
            "I-2026",
            "Respaldado",
        ),
    ],
    "98765432": [
        (
            "Luis Mendoza",
            "26555666",
            "Gestión de citas ambulatorias",
            "I-2026",
            "Pendiente",
        ),
    ],
}


class ConsultaTutoriasApp(ttk.Frame):
    def __init__(self, master: tk.Tk) -> None:
        super().__init__(master, padding=16)
        self.pack(fill="both", expand=True)

        self._configure_styles()
        self._build_header()
        self._build_search_bar()
        self._build_table()
        self._build_footer()

        # Carga inicial de ejemplo
        self.cedula_var.set("12345678")
        self.buscar()

    def _configure_styles(self) -> None:
        style = ttk.Style(self)
        available = set(style.theme_names())
        for preferred in ("vista", "clam", "default"):
            if preferred in available:
                style.theme_use(preferred)
                break

        tk_version = self.tk.call("info", "patchlevel")
        font_family = "Segoe UI" if "Segoe UI" in tkfont.families() else "TkDefaultFont"

        style.configure("Title.TLabel", font=(font_family, 15, "bold"))
        style.configure("Subtitle.TLabel", font=(font_family, 9), foreground="#4b5563")
        style.configure("Muted.TLabel", font=(font_family, 8), foreground="#6b7280")
        style.configure("Card.TLabelframe", padding=12)
        style.configure("Treeview", rowheight=28, font=(font_family, 9))
        style.configure("Treeview.Heading", font=(font_family, 9, "bold"))

        self._tk_version = tk_version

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
            text="Acumulado por cédula del docente (sin distinguir rol). Resguardo manual; sin emisión de PDF.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(2, 0))

    def _build_search_bar(self) -> None:
        box = ttk.Labelframe(self, text="Buscar docente", style="Card.TLabelframe")
        box.pack(fill="x", pady=(0, 12))

        ttk.Label(box, text="Cédula:").grid(row=0, column=0, padx=(0, 8), sticky="w")

        self.cedula_var = tk.StringVar()
        entry = ttk.Entry(box, textvariable=self.cedula_var, width=22)
        entry.grid(row=0, column=1, padx=(0, 8), sticky="w")
        entry.bind("<Return>", lambda _e: self.buscar())

        ttk.Button(box, text="Consultar", command=self.buscar).grid(
            row=0, column=2, padx=(0, 6)
        )
        ttk.Button(box, text="Limpiar", command=self.limpiar).grid(
            row=0, column=3, padx=(0, 12)
        )

        self.status_var = tk.StringVar(value="Listo")
        ttk.Label(box, textvariable=self.status_var, style="Subtitle.TLabel").grid(
            row=0, column=4, sticky="e"
        )
        box.columnconfigure(4, weight=1)

    def _build_table(self) -> None:
        container = ttk.Frame(self)
        container.pack(fill="both", expand=True)

        columns = ("estudiante", "cedula", "titulo", "periodo", "respaldo")
        self.tree = ttk.Treeview(
            container, columns=columns, show="headings", selectmode="browse"
        )

        headings: Dict[str, Tuple[str, int, Literal["w", "center"]]] = {
            "estudiante": ("Nombre del estudiante", 210, "w"),
            "cedula": ("Cédula", 110, "center"),
            "titulo": ("Título del informe", 330, "w"),
            "periodo": ("Periodo", 100, "center"),
            "respaldo": ("Respaldo", 110, "center"),
        }
        for col, (text, width, anchor) in headings.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor=anchor)

        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _build_footer(self) -> None:
        footer = ttk.Frame(self)
        footer.pack(fill="x", pady=(12, 0))

        ttk.Label(
            footer,
            text=f"Tk {self._tk_version} · Solo consulta (sin PDF ni constancias)",
            style="Muted.TLabel",
        ).pack(side="left")

        ttk.Button(
            footer, text="Copiar filas para apoyo manual", command=self.copiar_filas
        ).pack(side="right")

    def buscar(self) -> None:
        cedula = "".join(ch for ch in self.cedula_var.get() if ch.isdigit())
        self.cedula_var.set(cedula)

        for item in self.tree.get_children():
            self.tree.delete(item)

        if not cedula:
            self.status_var.set("Ingrese una cédula")
            return

        rows = SAMPLE_RECORDS.get(cedula, [])
        for row in rows:
            self.tree.insert("", "end", values=row)

        if not rows:
            self.status_var.set(f"Sin registros para C.I. {cedula}")
        else:
            pendientes = sum(1 for r in rows if r[4].lower() != "respaldado")
            extra = f" · {pendientes} pendiente(s)" if pendientes else ""
            self.status_var.set(f"{len(rows)} registro(s) acumulado(s){extra}")

    def limpiar(self) -> None:
        self.cedula_var.set("")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.status_var.set("Listo")

    def copiar_filas(self) -> None:
        items = self.tree.get_children()
        if not items:
            messagebox.showinfo("Sin datos", "No hay filas para copiar.")
            return

        lines = ["Estudiante\tCedula\tTitulo del informe\tPeriodo\tRespaldo"]
        for item in items:
            vals = self.tree.item(item, "values")
            lines.append("\t".join(str(v) for v in vals))

        self.clipboard_clear()
        self.clipboard_append("\n".join(lines))
        messagebox.showinfo(
            "Copiado", "Filas copiadas al portapapeles (formato tabular)."
        )


def main() -> None:
    root = tk.Tk()
    root.title("Tutorías de Pasantías — Prototipo")
    root.geometry("900x480")
    root.minsize(740, 360)

    ConsultaTutoriasApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
