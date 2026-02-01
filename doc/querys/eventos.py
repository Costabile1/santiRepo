from doc.db import get_db, cerrarConexion

def crear_evento(data):
    db = get_db()
    db.execute("""
        INSERT INTO eventos (lat, lng, descripcion, radius, imagen, usuario_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["latitud"],
        data["longitud"],
        data["descripcion"],
        data["radius"],
        data["imagen"],
        data["usuario_id"]
    ))
    cerrarConexion(db)

def buscar_eventos():
    db = get_db()
    cursor = db.execute("SELECT * FROM eventos")
    datos=cursor.fetchall() #devuelve lista de tupplas.
    cerrarConexion(db)
    print(datos)
    return datos