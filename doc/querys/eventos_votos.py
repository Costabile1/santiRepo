from doc.db import get_db, cerrarConexion

def crear_eventoVotos(evento_id,usuario_id,tipo):
    db = get_db()
    db.execute("INSERT INTO eventos_votos (evento_id, usuario_id , tipo)",
               (evento_id,usuario_id,tipo))
    cerrarConexion(db)
    
