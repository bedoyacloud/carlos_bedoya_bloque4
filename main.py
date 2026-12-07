"""Punto de entrada de la API de catálogo de servicios."""

from fastapi import FastAPI

from app.database import inicializar_bd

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