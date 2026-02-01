from doc.db import get_db, cerrarConexion

def seguir_evento(evento_id, usuario_id):
    db = get_db()
    db.execute("""
        INSERT INTO eventos_seguidos (evento_id, usuario_id)
        VALUES (?, ?)
    """, (evento_id, usuario_id))
    cerrarConexion(db)
