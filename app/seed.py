"""
Carga datos de ejemplo en la base SQLite: 4 productores, 2 publicaciones y 1 evento.

Uso (desde la carpeta backend_La_cosecha_de_los_pueblos):
    poetry run python -m app.seed

Es seguro ejecutarlo varias veces: si un registro con el mismo nombre ya
existe, no se vuelve a insertar.
Los registros no incluyen url_imagen (el frontend muestra una imagen por defecto).
"""

from app.config.database import conectar, crear_tablas


PRODUCTORES = [
    {
        "nombre_tienda": "Miel Melipona Xunáan Kab",
        "horario": "Lun a Sáb, 8:00 a 16:00",
        "ubicacion": "Maní, Yucatán",
        "descripcion": "Cooperativa de mujeres mayas que cuida colmenas de abeja melipona sin aguijón. Venden miel virgen, jabones y pomadas artesanales elaboradas con cera natural.",
    },
    {
        "nombre_tienda": "Hortalizas Doña Chela",
        "horario": "Mar a Dom, 7:00 a 14:00",
        "ubicacion": "Dzityá, Mérida, Yucatán",
        "descripcion": "Huerto familiar sin agroquímicos. Cada semana hay rábano, cilantro, chile habanero, tomate, lechuga y calabaza recién cosechados.",
    },
    {
        "nombre_tienda": "Café de Altura Los Cuchumatanes",
        "horario": "Lun a Vie, 9:00 a 18:00",
        "ubicacion": "Comitán, Chiapas",
        "descripcion": "Pequeños productores que cultivan café arábica bajo sombra. Ofrecen grano verde, tostado medio y oscuro, y molido al momento.",
    },
    {
        "nombre_tienda": "Quesería El Rancho de Don Beto",
        "horario": "Todos los días, 8:00 a 15:00",
        "ubicacion": "Tizimín, Yucatán",
        "descripcion": "Quesos frescos de leche de vaca de libre pastoreo: queso de bola, panela, sopero y crema. Elaborados a mano el mismo día.",
    },
]


PUBLICACIONES = [
    {
        "nombre_post": "¿Dónde consigo semilla de maíz criollo?",
        "nombre_del_usuario": "Lupita Canché",
        "fecha": "2026-11-28",
        "descripcion": "Quiero empezar una milpa pequeña en el patio de mi casa y busco semilla de maíz criollo (de preferencia xnuuk nal o maíz amarillo). ¿Alguien sabe de productores en la zona de Mérida que vendan o intercambien semilla? También acepto consejos para la temporada de siembra.",
    },
    {
        "nombre_post": "Receta: sikil pak con pepita de la cosecha",
        "nombre_del_usuario": "Mario Euán",
        "fecha": "2026-12-01",
        "descripcion": "Les comparto cómo preparo el sikil pak: tuesten 200 g de pepita de calabaza, asen 2 tomates y un chile habanero, y muelan todo con cebollina, cilantro, sal y un poco de agua hasta que quede cremoso. Usé tomate de Hortalizas Doña Chela y quedó buenísimo. Se acompaña con totopos.",
    },
]


EVENTOS = [
    {
        "nombre_evento": "Tianguis de la Cosecha Navideña 2026",
        "nombre_host": "Colectivo La Cosecha de los Pueblos",
        "fecha_inicio": "2026-12-19T09:00:00",
        "ubicacion": "Parque de Santa Ana, Mérida, Yucatán",
        "descripcion": "Mercado de productores locales para las fiestas: miel melipona, café de Chiapas, quesos de Tizimín y hortalizas recién cosechadas. Habrá degustaciones, talleres de cocina tradicional para niños y música de trova. Trae tu propia bolsa.",
    },
]


def sembrar(conexion, tabla, registros, campo_clave):
    """Inserta cada registro solo si no existe otro con el mismo valor en campo_clave."""
    insertados = 0
    for registro in registros:
        columnas = ", ".join(registro)
        marcadores = ", ".join("?" for _ in registro)
        cursor = conexion.execute(
            f"INSERT INTO {tabla} ({columnas}) "
            f"SELECT {marcadores} "
            f"WHERE NOT EXISTS (SELECT 1 FROM {tabla} WHERE {campo_clave} = ?)",
            (*registro.values(), registro[campo_clave]),
        )
        insertados += cursor.rowcount
    return insertados


def main():
    crear_tablas()
    with conectar() as conexion:
        nuevos_productores = sembrar(conexion, "productores", PRODUCTORES, "nombre_tienda")
        nuevas_publicaciones = sembrar(conexion, "publicaciones", PUBLICACIONES, "nombre_post")
        nuevos_eventos = sembrar(conexion, "eventos", EVENTOS, "nombre_evento")

    print(f"Productores insertados: {nuevos_productores} de {len(PRODUCTORES)}")
    print(f"Publicaciones insertadas: {nuevas_publicaciones} de {len(PUBLICACIONES)}")
    print(f"Eventos insertados: {nuevos_eventos} de {len(EVENTOS)}")


if __name__ == "__main__":
    main()
