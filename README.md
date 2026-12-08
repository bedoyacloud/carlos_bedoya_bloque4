# Catálogo de Servicios — API REST (PEC 4)

API REST construida con **FastAPI** y **SQLite** para gestionar el catálogo de
servicios de Carlos Bedoya (asesoría de visas, desarrollo web y seguimiento
del club de viajes inCruises).

Proyecto de la PEC 4 — CEI Sevilla, curso de Python.

## Requisitos

- Python 3.11 o superior

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

```bash
uvicorn main:app --reload
```

La API queda disponible en `http://127.0.0.1:8000`.
La documentación interactiva (Swagger) está en `http://127.0.0.1:8000/docs`.

## Endpoints

| Método | Ruta            | Descripción                              |
|--------|-----------------|-------------------------------------------|
| GET    | `/`             | Endpoint de prueba                        |
| POST   | `/items`        | Crea un nuevo servicio                    |
| GET    | `/items`        | Lista todos los servicios                 |
| GET    | `/items/{id}`   | Busca un servicio por id                  |
| PUT    | `/items/{id}`   | Modifica uno o varios campos de un servicio |
| DELETE | `/items/{id}`   | Elimina un servicio                       |

## Estructura del proyecto

```
carlos_bedoya_bloque4/
├── main.py              # Punto de entrada: define las rutas de FastAPI
├── requirements.txt
└── app/
    ├── __init__.py
    ├── database.py      # Conexión a SQLite y creación de la tabla
    ├── modelos.py        # Modelos Pydantic (entrada y actualización)
    └── logic.py          # Lógica de negocio: conecta rutas con la base de datos
```

## Logging

Los eventos clave (altas, bajas, modificaciones y errores 404) se registran en
`api.log` (no se sube al repositorio).
