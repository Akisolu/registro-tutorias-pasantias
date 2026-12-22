"""Persistencia explícita, banderas 0/1 y reintento ante bloqueos."""

import sqlite3
from pathlib import Path
from typing import Any

import pytest

from domain.ports import CasoPasantia, Docente, Empresa, Estudiante, TutorAsignado
from infrastructure.sqlite_caso_repository import SqliteCasoRepository

ESQUEMA = Path(__file__).resolve().parents[1] / "schema.sql"


def _repo(tmp_path: Path) -> SqliteCasoRepository:
    return SqliteCasoRepository(
        tmp_path / "casos.sqlite3",
        esquema=ESQUEMA,
        reintentos=3,
        espera_reintento_s=0,
    )


def _caso(
    *,
    cedula_estudiante: str = "V-12.345.678",
    rif: str = "J-12345678-9",
    anio: int = 2026,
    lapso: int = 1,
    respaldo: Any = True,
    rol: str = "academico",
    rol_nota: Any = None,
    modalidad: Any = None,
    nota_modalidad: Any = None,
) -> CasoPasantia:
    return CasoPasantia(
        estudiante=Estudiante(
            cedula=cedula_estudiante,
            nombres="Ana",
            apellidos="Pérez",
            carrera="Enfermería",
        ),
        empresa=Empresa(rif=rif, nombre="Hospital", direccion="Turén"),
        anio_academico=anio,
        lapso_orden=lapso,
        fecha_registro="2026-03-15",
        titulo_informe="Informe final",
        tutores=(
            TutorAsignado(
                docente=Docente(
                    cedula="E-1.234.567", nombres="Luis", apellidos="Gómez"
                ),
                rol=rol,
                rol_nota=rol_nota,
                respaldo_completo=respaldo,
            ),
        ),
        modalidad_pasantia=modalidad,
        nota_modalidad=nota_modalidad,
    )


def test_respaldo_explicito_cero_y_uno(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    primero = repo.registrar_caso(_caso(respaldo=True))
    segundo = repo.registrar_caso(
        _caso(
            cedula_estudiante="V-87.654.321",
            rif="J-87654321-0",
            lapso=2,
            respaldo=False,
        )
    )

    with sqlite3.connect(repo.ruta) as conn:
        valores = dict(
            conn.execute(
                "SELECT caso_id, respaldo_completo FROM caso_tutores"
            ).fetchall()
        )
    assert valores[primero] == 1
    assert valores[segundo] == 0


@pytest.mark.parametrize("valor_invalido", [1, 0, "1", "true", None])
def test_respaldo_rechaza_valores_no_bool(tmp_path: Path, valor_invalido: Any) -> None:
    repo = _repo(tmp_path)
    with pytest.raises(TypeError):
        repo.registrar_caso(_caso(respaldo=valor_invalido))


def test_rol_otro_con_nota_y_sin_nota(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    caso_id = repo.registrar_caso(_caso(rol="otro", rol_nota="Suplente"))
    with sqlite3.connect(repo.ruta) as conn:
        fila = conn.execute(
            "SELECT rol, rol_nota FROM caso_tutores WHERE caso_id = ?", (caso_id,)
        ).fetchone()
    assert fila == ("otro", "Suplente")

    with pytest.raises(ValueError):
        repo.registrar_caso(
            _caso(cedula_estudiante="V-22.222.222", rif="J-22222222-2", rol="otro")
        )


def test_modalidad_otro_exige_nota(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    with pytest.raises(ValueError):
        repo.registrar_caso(_caso(modalidad="otro"))
    caso_id = repo.registrar_caso(
        _caso(modalidad="otro", nota_modalidad="Rotación externa")
    )
    assert isinstance(caso_id, int)


def test_reintento_ante_database_is_locked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = _repo(tmp_path)  # el esquema se aplica antes de simular el bloqueo
    llamadas = {"n": 0}
    conectar_original = SqliteCasoRepository._conectar

    def conectar_con_bloqueo(self: SqliteCasoRepository) -> sqlite3.Connection:
        llamadas["n"] += 1
        if llamadas["n"] <= 2:
            raise sqlite3.OperationalError("database is locked")
        return conectar_original(self)

    monkeypatch.setattr(SqliteCasoRepository, "_conectar", conectar_con_bloqueo)
    caso_id = repo.registrar_caso(_caso())
    assert isinstance(caso_id, int)
    assert llamadas["n"] == 3


def test_consulta_por_cedula_docente(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    repo.registrar_caso(_caso(respaldo=False))
    resultados = repo.consultar_por_cedula_docente("E-1.234.567")
    assert len(resultados) == 1
    assert resultados[0].cedula_estudiante == "V12345678"
    assert resultados[0].periodo == "I-2026"
    assert resultados[0].estado_respaldo == "Pendiente"


def test_consultar_docente_por_cedula_existente(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    repo.registrar_caso(_caso())
    docente = repo.consultar_docente_por_cedula("e-1.234.567")
    assert docente == Docente(cedula="E1234567", nombres="Luis", apellidos="Gómez")


def test_consultar_docente_por_cedula_inexistente(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    assert repo.consultar_docente_por_cedula("V-99.999.999") is None


@pytest.mark.parametrize(
    ("cedula_invalida", "error"),
    [
        ("", ValueError),
        ("   ", ValueError),
        ("X1234567", ValueError),
        (1234567, TypeError),
        (None, TypeError),
    ],
)
def test_consultar_docente_por_cedula_invalida(
    tmp_path: Path, cedula_invalida: Any, error: type[Exception]
) -> None:
    repo = _repo(tmp_path)
    with pytest.raises(error):
        repo.consultar_docente_por_cedula(cedula_invalida)
