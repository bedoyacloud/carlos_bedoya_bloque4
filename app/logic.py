"""Lógica de negocio: conecta las rutas de FastAPI con la base de datos.

Aquí se traduce entre lo que pide el usuario (modelos Pydantic) y lo que
guarda la base de datos (filas de SQLite), y se decide cuándo lanzar un
error 404. Las rutas de main.py no acceden nunca a la base de datos
directamente: siempre pasan por estas funciones.
"""

from fastapi import HTTPException

from app.database import obtener_conexion
from app.modelos import ServicioActualizacion, ServicioEntrada


def crear_servicio(datos: ServicioEntrada) -> dict:
    """Guarda un nuevo servicio en la base de datos.

    Args:
        datos: Los datos del servicio ya validados por Pydantic.

    Returns:
        Un diccionario de confirmación con el id asignado por SQLite.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO servicios (nombre, descripcion, categoria, precio) "
        "VALUES (?, ?, ?, ?)",
        (datos.nombre, datos.descripcion, datos.categoria, datos.precio),
    )
    conexion.commit()
    nuevo_id = cursor.lastrowid
    conexion.close()

    return {"mensaje": "Servicio guardado con éxito", "id": nuevo_id}


def listar_servicios() -> list:
    """Devuelve todos los servicios guardados en el catálogo.

    Returns:
        Una lista de filas (cada una se comporta como un diccionario
        gracias a sqlite3.Row), lista para que FastAPI la convierta a JSON.
    """
    conexion = obtener_conexion()
    resultados = conexion.execute("SELECT * FROM servicios").fetchall()
    conexion.close()

    return [dict(fila) for fila in resultados]

def obtener_servicio(servicio_id: int) -> dict:
    """Busca un servicio por su id.

    Args:
        servicio_id: El id del servicio a buscar.

    Returns:
        Un diccionario con los datos del servicio encontrado.

    Raises:
        HTTPException: Error 404 si no existe ningún servicio con ese id.
    """
    conexion = obtener_conexion()
    fila = conexion.execute(
        "SELECT * FROM servicios WHERE id = ?", (servicio_id,)
    ).fetchone()
    conexion.close()

    if fila is None:
        raise HTTPException(status_code=404, detail="Elemento no encontrado")

    return dict(fila)

def actualizar_servicio(servicio_id: int, datos: ServicioActualizacion) -> dict:
    """Modifica uno o varios campos de un servicio existente.

    Solo se actualizan los campos que el usuario haya enviado; el resto
    conserva su valor actual.

    Args:
        servicio_id: El id del servicio a modificar.
        datos: Los campos a actualizar (los que vengan en None se ignoran).

    Returns:
        Un diccionario de confirmación.

    Raises:
        HTTPException: Error 404 si no existe ningún servicio con ese id.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("SELECT 1 FROM servicios WHERE id = ?", (servicio_id,))
    if cursor.fetchone() is None:
        conexion.close()
        raise HTTPException(status_code=404, detail="Elemento no encontrado")

    campos_a_actualizar = datos.model_dump(exclude_unset=True)

    for campo, valor in campos_a_actualizar.items():
        cursor.execute(
            f"UPDATE servicios SET {campo} = ? WHERE id = ?",
            (valor, servicio_id),
        )

    conexion.commit()
    conexion.close()

    return {"mensaje": f"Servicio {servicio_id} actualizado correctamente"}


def eliminar_servicio(servicio_id: int) -> dict:
    """Elimina un servicio del catálogo de forma definitiva.

    Args:
        servicio_id: El id del servicio a eliminar.

    Returns:
        Un diccionario de confirmación.

    Raises:
        HTTPException: Error 404 si no existe ningún servicio con ese id.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM servicios WHERE id = ?", (servicio_id,))

    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Elemento no encontrado")

    conexion.commit()
    conexion.close()

    return {"mensaje": f"Servicio {servicio_id} eliminado correctamente"}

def actualizar_servicio(servicio_id: int, datos: ServicioActualizacion) -> dict:
    """Modifica uno o varios campos de un servicio existente.

    Solo se actualizan los campos que el usuario haya enviado; el resto
    conserva su valor actual.

    Args:
        servicio_id: El id del servicio a modificar.
        datos: Los campos a actualizar (los que vengan en None se ignoran).

    Returns:
        Un diccionario de confirmación.

    Raises:
        HTTPException: Error 404 si no existe ningún servicio con ese id.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("SELECT 1 FROM servicios WHERE id = ?", (servicio_id,))
    if cursor.fetchone() is None:
        conexion.close()
        raise HTTPException(status_code=404, detail="Elemento no encontrado")

    campos_a_actualizar = datos.model_dump(exclude_unset=True)

    for campo, valor in campos_a_actualizar.items():
        cursor.execute(
            f"UPDATE servicios SET {campo} = ? WHERE id = ?",
            (valor, servicio_id),
        )

    conexion.commit()
    conexion.close()

    return {"mensaje": f"Servicio {servicio_id} actualizado correctamente"}


def eliminar_servicio(servicio_id: int) -> dict:
    """Elimina un servicio del catálogo de forma definitiva.

    Args:
        servicio_id: El id del servicio a eliminar.

    Returns:
        Un diccionario de confirmación.

    Raises:
        HTTPException: Error 404 si no existe ningún servicio con ese id.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM servicios WHERE id = ?", (servicio_id,))

    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Elemento no encontrado")

    conexion.commit()
    conexion.close()

    return {"mensaje": f"Servicio {servicio_id} eliminado correctamente"}