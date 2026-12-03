from pydantic import BaseModel, Field
from typing import Optional


class EventoCreate(BaseModel):
    nombre_evento: str
    nombre_host: str
    fecha_inicio: str
    ubicacion: str
    url_imagen: Optional[str] = None
    descripcion: str


class EventoResponse(EventoCreate):
    id: int