#from doc.db import get_db, cerrarConexion
import sqlite3


conn = sqlite3.connect("app.db")
conn.execute("DELETE FROM eventos")
conn.commit()
conn.close()