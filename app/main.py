from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.database import verificar_conexion
from app.routers import eventos, productores, publicaciones


app = FastAPI(
    title="La cosecha de los pueblos API",
    description="API para conectar consumidores con productores locales",
    version="1.0.0"
)


# Permitir la conexión desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(eventos.router)
app.include_router(productores.router)
app.include_router(publicaciones.router)


@app.get("/")
def inicio():
    return {
        "mensaje": "API de La cosecha de los pueblos funcionando"
    }


@app.get("/health")
def health():
    if verificar_conexion():
        return {
            "status": "ok",
            "database": "connected"
        }

    return {
        "status": "error",
        "database": "disconnected"
    }