from pydantic import BaseModel
from typing import Optional


class PublicacionCreate(BaseModel):
    nombre_post: str
    nombre_del_usuario: str
    fecha: str
    url_imagen: Optional[str] = None
    descripcion: str


class PublicacionResponse(PublicacionCreate):
    id: int