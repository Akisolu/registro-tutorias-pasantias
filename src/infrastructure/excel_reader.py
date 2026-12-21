"""Adaptador de ``ExcelReader`` con ``openpyxl`` en modo streaming.

Contrato de columnas (cabeceras canónicas, case-insensitive):

    cedula_estudiante, nombres_estudiante, apellidos_estudiante, carrera,
    rif_empresa, nombre_empresa, direccion_empresa,
    anio_academico, lapso_orden, fecha_registro, titulo_informe,
    modalidad_pasantia, nota_modalidad,
    docente_1_cedula, docente_1_nombres, docente_1_apellidos, docente_1_rol,
    docente_1_rol_nota, docente_1_respaldo_completo,
    docente_1_observacion_respaldo   (y los equivalentes para 2 y 3)

Es un contrato provisional: no hay Excel reales archivados (RA-9 pendiente).
Se puede reinterpretar con ``mapa_columnas`` sin tocar el código.
"""

from __future__ import annotations

from datetime import date, datetime
from pathlib import Path
from typing import Dict, Mapping, Optional, Sequence, Tuple

from openpyxl import load_workbook

from domain.normalizacion import normalizar_cedula, normalizar_rif
from domain.ports import (
    CasoPasantia,
    Docente,
    Empresa,
    Estudiante,
    ExcelReader,
    TutorAsignado,
)

_CABECERAS_BASE: Tuple[str, ...] = (
    "cedula_estudiante",
    "nombres_estudiante",
    "apellidos_estudiante",
    "carrera",
    "rif_empresa",
    "nombre_empresa",
    "direccion_empresa",
    "anio_academico",
    "lapso_orden",
    "fecha_registro",
    "titulo_informe",
    "modalidad_pasantia",
    "nota_modalidad",
)
_CAMPOS_TUTOR: Tuple[str, ...] = (
    "cedula",
    "nombres",
    "apellidos",
    "rol",
    "rol_nota",
    "respaldo_completo",
    "observacion_respaldo",
)
_TUTORES: Tuple[int, ...] = (1, 2, 3)
_ROLES: Tuple[str, ...] = ("academico", "metodologico", "institucional", "otro")
_MODALIDADES: Tuple[str, ...] = ("hospitalaria", "comunitaria", "no_aplica", "otro")
_AFIRMATIVOS: Tuple[str, ...] = ("1", "si", "sí", "s", "true")
_NEGATIVOS: Tuple[str, ...] = ("0", "no", "n", "false")


class OpenpyxlExcelReader(ExcelReader):
    """Lee casos históricos sin cargar el libro completo en memoria."""

    def __init__(self, mapa_columnas: Optional[Mapping[str, str]] = None) -> None:
        if mapa_columnas is not None:
            if not isinstance(mapa_columnas, Mapping):
                raise TypeError("mapa_columnas debe ser un Mapping o None")
            for clave, valor in mapa_columnas.items():
                if not isinstance(clave, str) or not isinstance(valor, str):
                    raise TypeError(
                        "las claves y los valores de mapa_columnas deben ser str"
                    )
        self.mapa_columnas = mapa_columnas

    def _clave(self, canonica: str) -> str:
        if self.mapa_columnas is None:
            return canonica
        return self.mapa_columnas.get(canonica, canonica)

    def _indices(self, cabecera: Tuple[object, ...]) -> Dict[str, int]:
        if not cabecera:
            raise ValueError("el Excel está vacío: no hay fila de cabecera")
        por_texto: Dict[str, int] = {}
        for posicion, valor in enumerate(cabecera):
            if not isinstance(valor, str):
                raise ValueError(f"la cabecera {posicion + 1} debe ser texto")
            por_texto[valor.strip().lower()] = posicion

        indices: Dict[str, int] = {}
        for canonica in _CABECERAS_BASE:
            actual = self._clave(canonica).strip().lower()
            if actual not in por_texto:
                raise ValueError(f"falta la columna obligatoria '{actual}'")
            indices[canonica] = por_texto[actual]

        for numero in _TUTORES:
            for campo in _CAMPOS_TUTOR:
                canonica = f"docente_{numero}_{campo}"
                actual = self._clave(canonica).strip().lower()
                if actual in por_texto:
                    indices[canonica] = por_texto[actual]
        return indices

    @staticmethod
    def _fila_vacia(fila: Tuple[object, ...]) -> bool:
        return all(
            valor is None or (isinstance(valor, str) and not valor.strip())
            for valor in fila
        )

    @staticmethod
    def _valor(
        fila: Tuple[object, ...], indices: Dict[str, int], canonica: str, numero: int
    ) -> object:
        posicion = indices[canonica]
        if posicion >= len(fila):
            raise ValueError(f"fila {numero}: falta la columna '{canonica}'")
        return fila[posicion]

    @classmethod
    def _texto_requerido(
        cls,
        fila: Tuple[object, ...],
        indices: Dict[str, int],
        canonica: str,
        numero: int,
    ) -> str:
        valor = cls._valor(fila, indices, canonica, numero)
        if not isinstance(valor, str):
            raise TypeError(
                f"fila {numero}: '{canonica}' debe ser texto; se recibió {type(valor).__name__}"
            )
        texto = valor.strip()
        if not texto:
            raise ValueError(f"fila {numero}: '{canonica}' está vacío")
        return texto

    @classmethod
    def _texto_opcional(
        cls,
        fila: Tuple[object, ...],
        indices: Dict[str, int],
        canonica: str,
        numero: int,
    ) -> Optional[str]:
        valor = cls._valor(fila, indices, canonica, numero)
        if valor is None:
            return None
        if not isinstance(valor, str):
            raise TypeError(
                f"fila {numero}: '{canonica}' debe ser texto; se recibió {type(valor).__name__}"
            )
        texto = valor.strip()
        if not texto:
            return None
        return texto

    @classmethod
    def _entero(
        cls,
        fila: Tuple[object, ...],
        indices: Dict[str, int],
        canonica: str,
        numero: int,
    ) -> int:
        valor = cls._valor(fila, indices, canonica, numero)
        if isinstance(valor, bool):
            raise TypeError(f"fila {numero}: '{canonica}' no puede ser bool")
        if isinstance(valor, int):
            return valor
        if isinstance(valor, float) and valor.is_integer():
            return int(valor)
        if isinstance(valor, str) and valor.strip().isdigit():
            return int(valor.strip())
        raise ValueError(
            f"fila {numero}: '{canonica}' debe ser entero; se recibió {valor!r}"
        )

    @classmethod
    def _fecha(
        cls,
        fila: Tuple[object, ...],
        indices: Dict[str, int],
        canonica: str,
        numero: int,
    ) -> str:
        valor = cls._valor(fila, indices, canonica, numero)
        if isinstance(valor, datetime):
            return valor.date().isoformat()
        if isinstance(valor, date):
            return valor.isoformat()
        if isinstance(valor, str):
            texto = valor.strip()
            return date.fromisoformat(texto).isoformat()
        raise ValueError(
            f"fila {numero}: '{canonica}' debe ser fecha ISO o de Excel; se recibió {valor!r}"
        )

    @classmethod
    def _respaldo(
        cls,
        fila: Tuple[object, ...],
        indices: Dict[str, int],
        canonica: str,
        numero: int,
    ) -> bool:
        valor = cls._valor(fila, indices, canonica, numero)
        if valor is True:
            return True
        if valor is False:
            return False
        if isinstance(valor, int) and valor in (0, 1):
            return valor == 1
        if isinstance(valor, str):
            texto = valor.strip().lower()
            if texto in _AFIRMATIVOS:
                return True
            if texto in _NEGATIVOS:
                return False
        raise ValueError(
            f"fila {numero}: '{canonica}' debe ser 0/1 explícito; se recibió {valor!r}"
        )

    @classmethod
    def _tutor(
        cls,
        fila: Tuple[object, ...],
        indices: Dict[str, int],
        numero_tutor: int,
        fila_numero: int,
    ) -> TutorAsignado:
        prefijo = f"docente_{numero_tutor}_"
        cedula = cls._texto_requerido(fila, indices, prefijo + "cedula", fila_numero)
        nombres = cls._texto_requerido(fila, indices, prefijo + "nombres", fila_numero)
        apellidos = cls._texto_requerido(
            fila, indices, prefijo + "apellidos", fila_numero
        )
        rol = cls._texto_requerido(fila, indices, prefijo + "rol", fila_numero)
        if rol not in _ROLES:
            raise ValueError(f"fila {fila_numero}: rol inválido {rol!r}")
        rol_nota = cls._texto_opcional(fila, indices, prefijo + "rol_nota", fila_numero)
        if rol == "otro" and rol_nota is None:
            raise ValueError(f"fila {fila_numero}: rol='otro' exige rol_nota")
        respaldo = cls._respaldo(
            fila, indices, prefijo + "respaldo_completo", fila_numero
        )
        observacion = cls._texto_opcional(
            fila, indices, prefijo + "observacion_respaldo", fila_numero
        )
        return TutorAsignado(
            docente=Docente(
                cedula=normalizar_cedula(cedula),
                nombres=nombres,
                apellidos=apellidos,
            ),
            rol=rol,
            rol_nota=rol_nota,
            respaldo_completo=respaldo,
            observacion_respaldo=observacion,
        )

    @classmethod
    def _caso(
        cls, fila: Tuple[object, ...], indices: Dict[str, int], numero: int
    ) -> CasoPasantia:
        cedula = cls._texto_requerido(fila, indices, "cedula_estudiante", numero)
        nombres = cls._texto_requerido(fila, indices, "nombres_estudiante", numero)
        apellidos = cls._texto_requerido(fila, indices, "apellidos_estudiante", numero)
        carrera = cls._texto_requerido(fila, indices, "carrera", numero)
        rif = cls._texto_requerido(fila, indices, "rif_empresa", numero)
        empresa = cls._texto_requerido(fila, indices, "nombre_empresa", numero)
        direccion = cls._texto_requerido(fila, indices, "direccion_empresa", numero)
        titulo = cls._texto_requerido(fila, indices, "titulo_informe", numero)
        anio = cls._entero(fila, indices, "anio_academico", numero)
        lapso = cls._entero(fila, indices, "lapso_orden", numero)
        if lapso not in (1, 2):
            raise ValueError(f"fila {numero}: lapso_orden debe ser 1 o 2")
        fecha = cls._fecha(fila, indices, "fecha_registro", numero)
        modalidad = cls._texto_opcional(fila, indices, "modalidad_pasantia", numero)
        if modalidad is not None and modalidad not in _MODALIDADES:
            raise ValueError(f"fila {numero}: modalidad inválida {modalidad!r}")
        nota_modalidad = cls._texto_opcional(fila, indices, "nota_modalidad", numero)
        if modalidad == "otro" and nota_modalidad is None:
            raise ValueError(f"fila {numero}: modalidad='otro' exige nota_modalidad")

        tutores = tuple(
            cls._tutor(fila, indices, numero_tutor, numero)
            for numero_tutor in _TUTORES
            if f"docente_{numero_tutor}_cedula" in indices
        )

        # Ningún objeto de dominio se construye antes de validar toda la fila.
        return CasoPasantia(
            estudiante=Estudiante(
                cedula=normalizar_cedula(cedula),
                nombres=nombres,
                apellidos=apellidos,
                carrera=carrera,
            ),
            empresa=Empresa(
                rif=normalizar_rif(rif), nombre=empresa, direccion=direccion
            ),
            anio_academico=anio,
            lapso_orden=lapso,
            fecha_registro=fecha,
            titulo_informe=titulo,
            tutores=tutores,
            modalidad_pasantia=modalidad,
            nota_modalidad=nota_modalidad,
        )

    def leer_casos(self, ruta: Path) -> Sequence[CasoPasantia]:
        if not isinstance(ruta, Path):
            raise TypeError("ruta debe ser pathlib.Path")
        libro = load_workbook(ruta, read_only=True, data_only=True)
        try:
            filas = libro.active.iter_rows(values_only=True)
            try:
                cabecera = next(filas)
            except StopIteration:
                raise ValueError("el Excel está vacío: no hay fila de cabecera")
            indices = self._indices(cabecera)
            casos = tuple(
                self._caso(fila, indices, numero)
                for numero, fila in enumerate(filas, start=2)
                if not self._fila_vacia(fila)
            )
            return casos
        finally:
            libro.close()
