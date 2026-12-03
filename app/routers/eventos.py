from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.config.database import database
from app.schemas.evento import EventoCreate

router = APIRouter(
    prefix="/eventos",
    tags=["Eventos"]
)

coleccion = database["eventos"]


def convertir_evento(evento):
    return {
        "id": str(evento["_id"]),
        "nombre_evento": evento["nombre_evento"],
        "nombre_host": evento["nombre_host"],
        "fecha_inicio": evento["fecha_inicio"],
        "ubicacion": evento["ubicacion"],
        "url_imagen": evento.get("url_imagen"),
        "descripcion": evento["descripcion"]
    }


# Consultar todos los eventos
@router.get("/")
def obtener_eventos():
    eventos = coleccion.find()
    return [convertir_evento(evento) for evento in eventos]


# Consultar un evento por ID
@router.get("/{evento_id}")
def obtener_evento(evento_id: str):
    if not ObjectId.is_valid(evento_id):
        raise HTTPException(status_code=400, detail="ID inválido")

    evento = coleccion.find_one({"_id": ObjectId(evento_id)})

    if evento is None:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    return convertir_evento(evento)


# Crear un evento
@router.post("/")
def crear_evento(evento: EventoCreate):
    resultado = coleccion.insert_one(evento.model_dump())

    nuevo_evento = coleccion.find_one({
        "_id": resultado.inserted_id
    })

    return convertir_evento(nuevo_evento)


# Eliminar un evento
@router.delete("/{evento_id}")
def eliminar_evento(evento_id: str):
    if not ObjectId.is_valid(evento_id):
        raise HTTPException(status_code=400, detail="ID inválido")

    resultado = coleccion.delete_one({
        "_id": ObjectId(evento_id)
    })

    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    return {"mensaje": "Evento eliminado correctamente"}