from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.config.database import database
from app.schemas.publicacion import PublicacionCreate

router = APIRouter(
    prefix="/publicaciones",
    tags=["Publicaciones"]
)

coleccion = database["publicaciones"]


def convertir_publicacion(publicacion):
    return {
        "id": str(publicacion["_id"]),
        "nombre_post": publicacion["nombre_post"],
        "nombre_del_usuario": publicacion["nombre_del_usuario"],
        "fecha": publicacion["fecha"],
        "url_imagen": publicacion.get("url_imagen"),
        "descripcion": publicacion["descripcion"]
    }


@router.get("/")
def obtener_publicaciones():
    publicaciones = coleccion.find()
    return [
        convertir_publicacion(publicacion)
        for publicacion in publicaciones
    ]


@router.get("/{publicacion_id}")
def obtener_publicacion(publicacion_id: str):
    if not ObjectId.is_valid(publicacion_id):
        raise HTTPException(status_code=400, detail="ID inválido")

    publicacion = coleccion.find_one({
        "_id": ObjectId(publicacion_id)
    })

    if publicacion is None:
        raise HTTPException(status_code=404, detail="Publicación no encontrada")

    return convertir_publicacion(publicacion)


@router.post("/")
def crear_publicacion(publicacion: PublicacionCreate):
    resultado = coleccion.insert_one(publicacion.model_dump())

    nueva_publicacion = coleccion.find_one({
        "_id": resultado.inserted_id
    })

    return convertir_publicacion(nueva_publicacion)


@router.delete("/{publicacion_id}")
def eliminar_publicacion(publicacion_id: str):
    if not ObjectId.is_valid(publicacion_id):
        raise HTTPException(status_code=400, detail="ID inválido")

    resultado = coleccion.delete_one({
        "_id": ObjectId(publicacion_id)
    })

    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Publicación no encontrada")

    return {"mensaje": "Publicación eliminada correctamente"}