from fastapi import APIRouter, HTTPException

from app.config import database as bd
from app.schemas.productor import ProductorCreate, ProductorResponse

router = APIRouter(
    prefix="/productores",
    tags=["Productores"]
)

TABLA = "productores"


@router.get("/", response_model=list[ProductorResponse])
def obtener_productores():
    return bd.listar(TABLA)


@router.get("/{productor_id}", response_model=ProductorResponse)
def obtener_productor(productor_id: int):
    productor = bd.obtener(TABLA, productor_id)

    if productor is None:
        raise HTTPException(status_code=404, detail="Productor no encontrado")

    return productor


@router.post("/", response_model=ProductorResponse, status_code=201)
def crear_productor(productor: ProductorCreate):
    return bd.insertar(TABLA, productor.model_dump())


@router.put("/{productor_id}", response_model=ProductorResponse)
def actualizar_productor(productor_id: int, productor: ProductorCreate):
    actualizado = bd.actualizar(TABLA, productor_id, productor.model_dump())

    if actualizado is None:
        raise HTTPException(status_code=404, detail="Productor no encontrado")

    return actualizado


@router.delete("/{productor_id}")
def eliminar_productor(productor_id: int):
    if not bd.eliminar(TABLA, productor_id):
        raise HTTPException(status_code=404, detail="Productor no encontrado")

    return {"mensaje": "Productor eliminado correctamente"}
