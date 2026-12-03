from pymongo import MongoClient
from app.config.settings import settings

# Conexión con MongoDB
client = MongoClient(settings.MONGODB_URL)

# Seleccionar la base de datos
database = client[settings.DATABASE_NAME]


# Comprobar la conexión
def verificar_conexion():
    try:
        client.admin.command("ping")
        return True
    except Exception:
        return False