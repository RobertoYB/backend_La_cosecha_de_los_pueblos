from fastapi import APIRouter, HTTPException

from app.config import database as bd
from app.schemas.publicacion import PublicacionCreate, PublicacionResponse

router = APIRouter(
    prefix="/publicaciones",
    tags=["Publicaciones"]
)

TABLA = "publicaciones"


@router.get("/", response_model=list[PublicacionResponse])
def obtener_publicaciones():
    return bd.listar(TABLA)


@router.get("/{publicacion_id}", response_model=PublicacionResponse)
def obtener_publicacion(publicacion_id: int):
    publicacion = bd.obtener(TABLA, publicacion_id)

    if publicacion is None:
        raise HTTPException(status_code=404, detail="Publicación no encontrada")

    return publicacion


@router.post("/", response_model=PublicacionResponse, status_code=201)
def crear_publicacion(publicacion: PublicacionCreate):
    return bd.insertar(TABLA, publicacion.model_dump())


@router.put("/{publicacion_id}", response_model=PublicacionResponse)
def actualizar_publicacion(publicacion_id: int, publicacion: PublicacionCreate):
    actualizada = bd.actualizar(TABLA, publicacion_id, publicacion.model_dump())

    if actualizada is None:
        raise HTTPException(status_code=404, detail="Publicación no encontrada")

    return actualizada


@router.delete("/{publicacion_id}")
def eliminar_publicacion(publicacion_id: int):
    if not bd.eliminar(TABLA, publicacion_id):
        raise HTTPException(status_code=404, detail="Publicación no encontrada")

    return {"mensaje": "Publicación eliminada correctamente"}
