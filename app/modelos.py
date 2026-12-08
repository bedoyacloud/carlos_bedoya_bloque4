"""Modelos Pydantic: definen la forma de los datos que entran y salen de la API.

Separar los modelos según la operación (uno para crear, otro para actualizar)
evita que el usuario tenga que reenviar todos los campos cuando solo quiere
cambiar uno, y deja claro qué es obligatorio en cada caso.
"""

from typing import Optional

from pydantic import BaseModel


class ServicioEntrada(BaseModel):
    """Datos obligatorios para dar de alta un nuevo servicio (POST /items).

    Attributes:
        nombre: Nombre o título del servicio.
        descripcion: Descripción breve de en qué consiste el servicio.
        categoria: Categoría a la que pertenece (ej. "Tecnología", "Viajes").
        precio: Precio del servicio, en euros.
    """

    nombre: str
    descripcion: str
    categoria: str
    precio: float


class ServicioActualizacion(BaseModel):
    """Datos opcionales para modificar un servicio existente (PUT /items/{id}).

    Todos los campos son opcionales: el usuario solo envía los que quiere
    cambiar. Los campos que no se envíen conservan su valor actual.
    """

    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    categoria: Optional[str] = None
    precio: Optional[float] = None
