"""Capa de acceso a datos: conexión a SQLite y creación de la tabla.

Toda la lógica SQL del proyecto vive en este archivo. Ningún otro módulo
debe escribir sentencias SQL directamente: main.py y logic.py solo llaman
a las funciones definidas aquí.
"""

import sqlite3

NOMBRE_BD = "catalogo.db"


def obtener_conexion() -> sqlite3.Connection:
    """Abre una conexión nueva a la base de datos SQLite.

    Configura row_factory en sqlite3.Row para que cada fila se comporte
    como un diccionario (acceso por nombre de columna, ej. fila["nombre"]),
    en vez de una tupla posicional sin significado.
    """
    conexion = sqlite3.connect(NOMBRE_BD)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_bd() -> None:
    """Crea la tabla 'servicios' si todavía no existe.

    Se ejecuta una sola vez, al arrancar la aplicación (ver main.py).
    Gracias a 'IF NOT EXISTS', si el servidor se reinicia, la tabla y
    sus datos existentes se conservan tal cual estaban.
    """
    conexion = obtener_conexion()
    conexion.execute(
        """
        CREATE TABLE IF NOT EXISTS servicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL
        )
        """
    )
    conexion.commit()
    conexion.close()
