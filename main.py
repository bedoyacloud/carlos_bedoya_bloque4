"""Punto de entrada de la API de catálogo de servicios."""

from fastapi import FastAPI

from app.database import inicializar_bd
from app.logic import crear_servicio, listar_servicios, obtener_servicio
from app.modelos import ServicioEntrada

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