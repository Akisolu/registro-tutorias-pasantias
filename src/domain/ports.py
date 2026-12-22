from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Sequence


@dataclass
class Estudiante:
    cedula: str
    nombres: str
    apellidos: str
    carrera: str


@dataclass
class Docente:
    cedula: str
    nombres: str
    apellidos: str


@dataclass
class Empresa:
    rif: str
    nombre: str
    direccion: str


@dataclass
class TutorAsignado:
    docente: Docente
    rol: str
    rol_nota: Optional[str] = None
    respaldo_completo: bool = False
    observacion_respaldo: Optional[str] = None


@dataclass
class CasoPasantia:
    estudiante: Estudiante
    empresa: Empresa
    anio_academico: int
    lapso_orden: int
    fecha_registro: str
    titulo_informe: str
    tutores: Sequence[TutorAsignado]
    modalidad_pasantia: Optional[str] = None
    nota_modalidad: Optional[str] = None


@dataclass
class ConsultaDocente:
    nombre_estudiante: str
    cedula_estudiante: str
    carrera_estudiante: str
    titulo_informe: str
    periodo: str
    estado_respaldo: str


class CasoRepository(ABC):
    @abstractmethod
    def registrar_caso(self, caso: CasoPasantia) -> int:
        """Registra un caso y devuelve su identificador."""

    @abstractmethod
    def consultar_por_cedula_docente(self, cedula: str) -> Sequence[ConsultaDocente]:
        """Devuelve todos los periodos acumulados del docente."""

    @abstractmethod
    def consultar_docente_por_cedula(self, cedula: str) -> Optional[Docente]:
        """Devuelve el docente registrado para la cédula normalizada o None si no existe."""


class ExcelReader(ABC):
    @abstractmethod
    def leer_casos(self, ruta: Path) -> Sequence[CasoPasantia]:
        """Lee casos históricos desde un archivo Excel."""


class BackupStore(ABC):
    @abstractmethod
    def crear_respaldo(self, destino: Path) -> Path:
        """Crea un respaldo y devuelve la ruta usada."""
