"""Adaptador SQLite de ``CasoRepository`` sobre ``schema.sql``.

Cada operación abre su propia conexión: no se comparten conexiones entre
hilos. Las claves foráneas y el ``busy_timeout`` se fijan por conexión y los
bloqueos de escritura se reintentan un número acotado de veces.
"""

from __future__ import annotations

import sqlite3
import time
from datetime import date
from pathlib import Path
from typing import Callable, Optional, Sequence, Tuple, TypeVar

from domain.normalizacion import normalizar_cedula, normalizar_rif
from domain.ports import (
    CasoPasantia,
    CasoRepository,
    ConsultaDocente,
    Docente,
    Empresa,
    Estudiante,
    TutorAsignado,
)

T = TypeVar("T")

_ROLES: Tuple[str, ...] = ("academico", "metodologico", "institucional", "otro")
_MODALIDADES: Tuple[str, ...] = ("hospitalaria", "comunitaria", "no_aplica", "otro")


def _exigir_texto(valor: object, nombre: str) -> str:
    if not isinstance(valor, str):
        raise TypeError(f"{nombre} debe ser str; se recibió {type(valor).__name__}")
    texto = valor.strip()
    if not texto:
        raise ValueError(f"{nombre} está vacío")
    return texto


def _texto_opcional(valor: object, nombre: str) -> Optional[str]:
    if valor is None:
        return None
    if not isinstance(valor, str):
        raise TypeError(
            f"{nombre} debe ser str o None; se recibió {type(valor).__name__}"
        )
    texto = valor.strip()
    if not texto:
        raise ValueError(f"{nombre} no puede estar vacío; use None si no aplica")
    return texto


def _exigir_entero(valor: object, nombre: str) -> int:
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise TypeError(f"{nombre} debe ser int; se recibió {type(valor).__name__}")
    return valor


def _respaldo_a_entero(valor: object) -> int:
    """Mapeo explícito ``bool`` -> ``0``/``1``; rechaza enteros y cadenas."""
    if valor is True:
        return 1
    if valor is False:
        return 0
    raise TypeError(
        f"respaldo_completo debe ser bool exacto; se recibió {type(valor).__name__}"
    )


def _validar_fecha(valor: object) -> str:
    texto = _exigir_texto(valor, "fecha_registro")
    # Falla con ValueError si no es una fecha ISO válida; se conserva el texto.
    return date.fromisoformat(texto).isoformat()


class SqliteCasoRepository(CasoRepository):
    """Persiste casos en SQLite aplicando ``schema.sql`` de forma explícita."""

    def __init__(
        self,
        ruta: Path,
        esquema: Optional[Path] = None,
        busy_timeout_ms: int = 5000,
        reintentos: int = 5,
        espera_reintento_s: float = 0.05,
    ) -> None:
        if not isinstance(ruta, Path):
            raise TypeError("ruta debe ser pathlib.Path")
        if esquema is not None and not isinstance(esquema, Path):
            raise TypeError("esquema debe ser pathlib.Path o None")
        if isinstance(busy_timeout_ms, bool) or not isinstance(busy_timeout_ms, int):
            raise TypeError("busy_timeout_ms debe ser int")
        if isinstance(reintentos, bool) or not isinstance(reintentos, int):
            raise TypeError("reintentos debe ser int")
        if reintentos < 1:
            raise ValueError("reintentos debe ser >= 1")
        if isinstance(espera_reintento_s, bool) or not isinstance(
            espera_reintento_s, (int, float)
        ):
            raise TypeError("espera_reintento_s debe ser número")
        self.ruta = ruta
        self.busy_timeout_ms = busy_timeout_ms
        self.reintentos = reintentos
        self.espera_reintento_s = espera_reintento_s
        if esquema is not None:
            self.ejecutar_script(esquema.read_text(encoding="utf-8"))

    def _conectar(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.ruta), timeout=self.busy_timeout_ms / 1000.0)
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute(f"PRAGMA busy_timeout = {self.busy_timeout_ms}")
        return conn

    def _con_reintento(self, operacion: Callable[[sqlite3.Connection], T]) -> T:
        for intento in range(self.reintentos):
            conn: Optional[sqlite3.Connection] = None
            try:
                conn = self._conectar()
                with conn:
                    return operacion(conn)
            except sqlite3.OperationalError as exc:
                mensaje = str(exc).lower()
                if "locked" not in mensaje and "busy" not in mensaje:
                    raise
                if intento == self.reintentos - 1:
                    raise
                time.sleep(self.espera_reintento_s * (intento + 1))
            finally:
                if conn is not None:
                    conn.close()
        raise AssertionError("ruta inalcanzable")

    def ejecutar_script(self, sql: str) -> None:
        if not isinstance(sql, str):
            raise TypeError("sql debe ser str")

        def operacion(conn: sqlite3.Connection) -> None:
            conn.executescript(sql)

        self._con_reintento(operacion)

    @staticmethod
    def _id_carrera(conn: sqlite3.Connection, nombre: object) -> int:
        texto = _exigir_texto(nombre, "carrera")
        fila = conn.execute(
            "SELECT id FROM carreras WHERE nombre = ?", (texto,)
        ).fetchone()
        if fila is not None:
            return _exigir_entero(fila[0], "carreras.id")
        cursor = conn.execute("INSERT INTO carreras (nombre) VALUES (?)", (texto,))
        return _exigir_entero(cursor.lastrowid, "carreras.id")

    @staticmethod
    def _id_estudiante(conn: sqlite3.Connection, estudiante: object) -> int:
        if not isinstance(estudiante, Estudiante):
            raise TypeError("estudiante debe ser Estudiante")
        cedula = normalizar_cedula(estudiante.cedula)
        nombres = _exigir_texto(estudiante.nombres, "nombres")
        apellidos = _exigir_texto(estudiante.apellidos, "apellidos")
        carrera_id = SqliteCasoRepository._id_carrera(conn, estudiante.carrera)
        fila = conn.execute(
            "SELECT id, nombres, apellidos, carrera_id FROM estudiantes WHERE cedula = ?",
            (cedula,),
        ).fetchone()
        if fila is not None:
            actual = (fila[1], fila[2], fila[3])
            esperado = (nombres, apellidos, carrera_id)
            if actual != esperado:
                raise ValueError(
                    f"cédula {cedula} ya existe con datos distintos; revisar antes de registrar"
                )
            return _exigir_entero(fila[0], "estudiantes.id")
        cursor = conn.execute(
            "INSERT INTO estudiantes (cedula, nombres, apellidos, carrera_id) "
            "VALUES (?, ?, ?, ?)",
            (cedula, nombres, apellidos, carrera_id),
        )
        return _exigir_entero(cursor.lastrowid, "estudiantes.id")

    @staticmethod
    def _id_empresa(conn: sqlite3.Connection, empresa: object) -> int:
        if not isinstance(empresa, Empresa):
            raise TypeError("empresa debe ser Empresa")
        rif = normalizar_rif(empresa.rif)
        nombre = _exigir_texto(empresa.nombre, "nombre")
        direccion = _exigir_texto(empresa.direccion, "direccion")
        fila = conn.execute(
            "SELECT id, nombre, direccion FROM empresas WHERE rif = ?", (rif,)
        ).fetchone()
        if fila is not None:
            if (fila[1], fila[2]) != (nombre, direccion):
                raise ValueError(
                    f"RIF {rif} ya existe con datos distintos; revisar antes de registrar"
                )
            return _exigir_entero(fila[0], "empresas.id")
        cursor = conn.execute(
            "INSERT INTO empresas (rif, nombre, direccion) VALUES (?, ?, ?)",
            (rif, nombre, direccion),
        )
        return _exigir_entero(cursor.lastrowid, "empresas.id")

    @staticmethod
    def _id_docente(conn: sqlite3.Connection, docente: object) -> int:
        if not isinstance(docente, Docente):
            raise TypeError("docente debe ser Docente")
        cedula = normalizar_cedula(docente.cedula)
        nombres = _exigir_texto(docente.nombres, "nombres")
        apellidos = _exigir_texto(docente.apellidos, "apellidos")
        fila = conn.execute(
            "SELECT id, nombres, apellidos FROM docentes WHERE cedula = ?", (cedula,)
        ).fetchone()
        if fila is not None:
            if (fila[1], fila[2]) != (nombres, apellidos):
                raise ValueError(
                    f"cédula {cedula} ya existe con datos distintos; revisar antes de registrar"
                )
            return _exigir_entero(fila[0], "docentes.id")
        cursor = conn.execute(
            "INSERT INTO docentes (cedula, nombres, apellidos) VALUES (?, ?, ?)",
            (cedula, nombres, apellidos),
        )
        return _exigir_entero(cursor.lastrowid, "docentes.id")

    def registrar_caso(self, caso: CasoPasantia) -> int:
        if not isinstance(caso, CasoPasantia):
            raise TypeError("caso debe ser CasoPasantia")

        def operacion(conn: sqlite3.Connection) -> int:
            anio = _exigir_entero(caso.anio_academico, "anio_academico")
            lapso = _exigir_entero(caso.lapso_orden, "lapso_orden")
            if lapso not in (1, 2):
                raise ValueError("lapso_orden debe ser 1 o 2")
            fecha = _validar_fecha(caso.fecha_registro)
            titulo = _exigir_texto(caso.titulo_informe, "titulo_informe")
            modalidad = _texto_opcional(caso.modalidad_pasantia, "modalidad_pasantia")
            if modalidad is not None and modalidad not in _MODALIDADES:
                raise ValueError(f"modalidad_pasantia inválida: {modalidad!r}")
            nota_modalidad = _texto_opcional(caso.nota_modalidad, "nota_modalidad")
            if modalidad == "otro" and nota_modalidad is None:
                raise ValueError("modalidad_pasantia='otro' exige nota_modalidad")

            estudiante_id = self._id_estudiante(conn, caso.estudiante)
            empresa_id = self._id_empresa(conn, caso.empresa)

            tutores = tuple(caso.tutores)
            docentes_ids = [self._id_docente(conn, tutor.docente) for tutor in tutores]

            cursor = conn.execute(
                "INSERT INTO casos_pasantia (nucleo, anio_academico, lapso_orden, "
                "fecha_registro, titulo_informe, modalidad_pasantia, nota_modalidad, "
                "estudiante_id, empresa_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    "Turén",
                    anio,
                    lapso,
                    fecha,
                    titulo,
                    modalidad,
                    nota_modalidad,
                    estudiante_id,
                    empresa_id,
                ),
            )
            caso_id = _exigir_entero(cursor.lastrowid, "casos_pasantia.id")

            for tutor, docente_id in zip(tutores, docentes_ids):
                if not isinstance(tutor, TutorAsignado):
                    raise TypeError("cada tutor debe ser TutorAsignado")
                rol = _exigir_texto(tutor.rol, "rol")
                if rol not in _ROLES:
                    raise ValueError(f"rol inválido: {rol!r}")
                rol_nota = _texto_opcional(tutor.rol_nota, "rol_nota")
                if rol == "otro" and rol_nota is None:
                    raise ValueError("rol='otro' exige rol_nota")
                observacion = _texto_opcional(
                    tutor.observacion_respaldo, "observacion_respaldo"
                )
                respaldo = _respaldo_a_entero(tutor.respaldo_completo)
                conn.execute(
                    "INSERT INTO caso_tutores (caso_id, docente_id, rol, rol_nota, "
                    "respaldo_completo, observacion_respaldo) VALUES (?, ?, ?, ?, ?, ?)",
                    (caso_id, docente_id, rol, rol_nota, respaldo, observacion),
                )
            return caso_id

        return self._con_reintento(operacion)

    def consultar_por_cedula_docente(self, cedula: str) -> Sequence[ConsultaDocente]:
        cedula_canonical = normalizar_cedula(cedula)

        def operacion(conn: sqlite3.Connection) -> Sequence[ConsultaDocente]:
            filas = conn.execute(
                "SELECT nombre_estudiante, cedula_estudiante, carrera_estudiante, "
                "titulo_informe, periodo, estado_respaldo FROM v_consulta_docente "
                "WHERE cedula_docente = ? ORDER BY anio_academico, lapso_orden",
                (cedula_canonical,),
            ).fetchall()
            return tuple(
                ConsultaDocente(
                    nombre_estudiante=_exigir_texto(fila[0], "nombre_estudiante"),
                    cedula_estudiante=_exigir_texto(fila[1], "cedula_estudiante"),
                    carrera_estudiante=_exigir_texto(fila[2], "carrera_estudiante"),
                    titulo_informe=_exigir_texto(fila[3], "titulo_informe"),
                    periodo=_exigir_texto(fila[4], "periodo"),
                    estado_respaldo=_exigir_texto(fila[5], "estado_respaldo"),
                )
                for fila in filas
            )

        return self._con_reintento(operacion)

    def consultar_docente_por_cedula(self, cedula: str) -> Optional[Docente]:
        cedula_canonical = normalizar_cedula(cedula)

        def operacion(conn: sqlite3.Connection) -> Optional[Docente]:
            fila = conn.execute(
                "SELECT cedula, nombres, apellidos FROM docentes WHERE cedula = ?",
                (cedula_canonical,),
            ).fetchone()
            if fila is None:
                return None
            return Docente(
                cedula=_exigir_texto(fila[0], "cedula"),
                nombres=_exigir_texto(fila[1], "nombres"),
                apellidos=_exigir_texto(fila[2], "apellidos"),
            )

        return self._con_reintento(operacion)
