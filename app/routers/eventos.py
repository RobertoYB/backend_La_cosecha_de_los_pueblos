from fastapi import APIRouter, HTTPException

from app.config import database as bd
from app.schemas.evento import EventoCreate, EventoResponse

router = APIRouter(
    prefix="/eventos",
    tags=["Eventos"]
)

TABLA = "eventos"


# Consultar todos los eventos
@router.get("/", response_model=list[EventoResponse])
def obtener_eventos():
    return bd.listar(TABLA)


# Consultar un evento por ID
@router.get("/{evento_id}", response_model=EventoResponse)
def obtener_evento(evento_id: int):
    evento = bd.obtener(TABLA, evento_id)

    if evento is None:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    return evento


# Crear un evento
@router.post("/", response_model=EventoResponse, status_code=201)
def crear_evento(evento: EventoCreate):
    return bd.insertar(TABLA, evento.model_dump())


# Actualizar un evento por ID
@router.put("/{evento_id}", response_model=EventoResponse)
def actualizar_evento(evento_id: int, evento: EventoCreate):
    actualizado = bd.actualizar(TABLA, evento_id, evento.model_dump())

    if actualizado is None:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    return actualizado


# Eliminar un evento
@router.delete("/{evento_id}")
def eliminar_evento(evento_id: int):
    if not bd.eliminar(TABLA, evento_id):
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    return {"mensaje": "Evento eliminado correctamente"}
