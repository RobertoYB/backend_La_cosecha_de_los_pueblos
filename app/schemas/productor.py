from pydantic import BaseModel
from typing import Optional


class ProductorCreate(BaseModel):
    nombre_tienda: str
    horario: str
    ubicacion: str
    url_imagen: Optional[str] = None
    descripcion: str


class ProductorResponse(ProductorCreate):
    id: int