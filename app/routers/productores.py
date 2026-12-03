from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.config.database import database
from app.schemas.productor import ProductorCreate

router = APIRouter(
    prefix="/productores",
    tags=["Productores"]
)

coleccion = database["productores"]


def convertir_productor(productor):
    return {
        "id": str(productor["_id"]),
        "nombre_tienda": productor["nombre_tienda"],
        "horario": productor["horario"],
        "ubicacion": productor["ubicacion"],
        "url_imagen": productor.get("url_imagen"),
        "descripcion": productor["descripcion"]
    }


@router.get("/")
def obtener_productores():
    productores = coleccion.find()
    return [
        convertir_productor(productor)
        for productor in productores
    ]


@router.get("/{productor_id}")
def obtener_productor(productor_id: str):
    if not ObjectId.is_valid(productor_id):
        raise HTTPException(status_code=400, detail="ID inválido")

    productor = coleccion.find_one({
        "_id": ObjectId(productor_id)
    })

    if productor is None:
        raise HTTPException(status_code=404, detail="Productor no encontrado")

    return convertir_productor(productor)


@router.post("/")
def crear_productor(productor: ProductorCreate):
    resultado = coleccion.insert_one(productor.model_dump())

    nuevo_productor = coleccion.find_one({
        "_id": resultado.inserted_id
    })

    return convertir_productor(nuevo_productor)


@router.delete("/{productor_id}")
def eliminar_productor(productor_id: str):
    if not ObjectId.is_valid(productor_id):
        raise HTTPException(status_code=400, detail="ID inválido")

    resultado = coleccion.delete_one({
        "_id": ObjectId(productor_id)
    })

    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Productor no encontrado")

    return {"mensaje": "Productor eliminado correctamente"}