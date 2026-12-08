"""Punto de entrada de la API de catálogo de servicios."""

import logging
import os

from fastapi import FastAPI

from app.database import inicializar_bd
from app.logic import (
    crear_servicio,
    eliminar_servicio,
    listar_servicios,
    obtener_servicio,
    actualizar_servicio,
)
from app.modelos import ServicioActualizacion, ServicioEntrada

CARPETA = os.path.dirname(os.path.abspath(__file__))

logging.basicConfig(
    filename=os.path.join(CARPETA, "api.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

inicializar_bd()  # Crea la tabla "servicios" si todavía no existe

app = FastAPI(
    title="Catálogo de Servicios",
    description="API para gestionar los servicios de Carlos Bedoya (visas, desarrollo web, viajes)",
    version="1.0.0",
)


@app.get("/")
def inicio():
    """Endpoint de prueba para confirmar que el servidor está funcionando."""
    return {"mensaje": "Hola Mundo, la API está funcionando correctamente"}


@app.post("/items")
def crear_item(datos: ServicioEntrada):
    """Crea un nuevo servicio en el catálogo."""
    return crear_servicio(datos)


@app.get("/items")
def listar_items():
    """Devuelve el listado completo de servicios del catálogo."""
    return listar_servicios()


@app.get("/items/{item_id}")
def obtener_item(item_id: int):
    """Busca un servicio específico por su id."""
    return obtener_servicio(item_id)

@app.put("/items/{item_id}")
def actualizar_item(item_id: int, datos: ServicioActualizacion):
    """Modifica uno o varios campos de un servicio existente."""
    return actualizar_servicio(item_id, datos)


@app.delete("/items/{item_id}")
def eliminar_item(item_id: int):
    """Elimina un servicio del catálogo de forma definitiva."""
    return eliminar_servicio(item_id)
