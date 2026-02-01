from doc.db import get_db, cerrarConexion

def crear_usuario(data):
    db = get_db()
    db.execute("""
        INSERT INTO usuarios (alias,email,password)
        VALUES (?, ?, ?)
    """, (
        data["username"],
        data["email"],
        data["password"],
    ))
    cerrarConexion(db)

def validar_datos_usuario(data):
    db = get_db()
    cursor = db.execute("Select * FROM Usuarios WHERE email= ? AND password=?", 
               (data["email"],data["password"]) )
    datos=cursor.fetchall() #devuelve lista de tupplas.
    cerrarConexion(db)
    print(datos)
    return datos

def obtener_id_usuario(data):
    db = get_db()
    cursor = db.execute("Select id FROM Usuarios WHERE email= ? AND password=?",
                        (data["email"],data["password"]))
    id=cursor.fetchall()
    cerrarConexion(db)
    return id

def obtener_usuario(id):
    print(f"el id es: {id}")
    db = get_db()
    cursor = db.execute("Select alias FROM Usuarios WHERE id=?" ,
                        (id,))
    usuario=cursor.fetchall()
    cerrarConexion(db)
    return usuario