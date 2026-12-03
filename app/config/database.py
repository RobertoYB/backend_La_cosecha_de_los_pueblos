import sqlite3
from contextlib import contextmanager
from pathlib import Path

from app.config.settings import settings


# Ruta del archivo de la base de datos (relativa a la carpeta del backend)
RUTA_BD = Path(settings.DATABASE_PATH)


TABLAS = """
CREATE TABLE IF NOT EXISTS productores (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_tienda TEXT NOT NULL,
    horario       TEXT NOT NULL,
    ubicacion     TEXT NOT NULL,
    url_imagen    TEXT,
    descripcion   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS publicaciones (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_post        TEXT NOT NULL,
    nombre_del_usuario TEXT NOT NULL,
    fecha              TEXT NOT NULL,
    url_imagen         TEXT,
    descripcion        TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS eventos (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_evento TEXT NOT NULL,
    nombre_host   TEXT NOT NULL,
    fecha_inicio  TEXT NOT NULL,
    ubicacion     TEXT NOT NULL,
    url_imagen    TEXT,
    descripcion   TEXT NOT NULL
);
"""


@contextmanager
def conectar():
    """Abre una conexión, confirma los cambios al terminar y siempre la cierra."""
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row
    try:
        with conexion:  # commit si todo sale bien, rollback si hay error
            yield conexion
    finally:
        conexion.close()


def crear_tablas():
    RUTA_BD.parent.mkdir(parents=True, exist_ok=True)
    with conectar() as conexion:
        conexion.executescript(TABLAS)


# Comprobar la conexión
def verificar_conexion():
    try:
        with conectar() as conexion:
            conexion.execute("SELECT 1")
        return True
    except sqlite3.Error:
        return False


# --- Operaciones comunes ---
# `tabla` y los nombres de columnas vienen del propio código (routers y
# esquemas de Pydantic), nunca del usuario; los valores van como parámetros.

def listar(tabla: str) -> list[dict]:
    with conectar() as conexion:
        filas = conexion.execute(f"SELECT * FROM {tabla} ORDER BY id").fetchall()
    return [dict(fila) for fila in filas]


def obtener(tabla: str, registro_id: int) -> dict | None:
    with conectar() as conexion:
        fila = conexion.execute(
            f"SELECT * FROM {tabla} WHERE id = ?", (registro_id,)
        ).fetchone()
    return dict(fila) if fila else None


def insertar(tabla: str, datos: dict) -> dict:
    columnas = ", ".join(datos)
    marcadores = ", ".join("?" for _ in datos)
    with conectar() as conexion:
        cursor = conexion.execute(
            f"INSERT INTO {tabla} ({columnas}) VALUES ({marcadores})",
            tuple(datos.values()),
        )
        fila = conexion.execute(
            f"SELECT * FROM {tabla} WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
    return dict(fila)


def actualizar(tabla: str, registro_id: int, datos: dict) -> dict | None:
    """Reemplaza los campos del registro; devuelve None si el id no existe."""
    asignaciones = ", ".join(f"{columna} = ?" for columna in datos)
    with conectar() as conexion:
        cursor = conexion.execute(
            f"UPDATE {tabla} SET {asignaciones} WHERE id = ?",
            (*datos.values(), registro_id),
        )
        if cursor.rowcount == 0:
            return None
        fila = conexion.execute(
            f"SELECT * FROM {tabla} WHERE id = ?", (registro_id,)
        ).fetchone()
    return dict(fila)


def eliminar(tabla: str, registro_id: int) -> bool:
    with conectar() as conexion:
        cursor = conexion.execute(
            f"DELETE FROM {tabla} WHERE id = ?", (registro_id,)
        )
    return cursor.rowcount > 0
