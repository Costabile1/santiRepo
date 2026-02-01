import sqlite3 as sql


def createDB():
    conn = sql.connect("DataBase.db")
    conn.commit()
    conn.close()

def createTable():
    conn = sql.connect("DataBase.db")
    cursor = conn.cursor()

    cursor.execute(
        """ CREATE TABLE IF NOT EXISTS DataBase (
            user_id text,
            latitud float,
            longitud float,
            radius integer,
            description text,
            priority integer,
            created_at date,
        )"""
    )
    print(cursor.fetchall())
    conn.commit()
    conn.close()

"""
def insertarRow(dic):
    conn = sql.connect("DataBase.db")
    cursor = conn.cursor()

    instrunccion = f"INSERT INTO DataBase VALUES ('{nombre}', {followers} , {subs})"
    cursor.execute(instrunccion)

    conn.commit()
    conn.close()
"""
def readRows():
    conn = sql.connect("DataBase.db")
    cursor = conn.cursor()
    instrunccion = f"SELECT * FROM DataBase"
    cursor.execute(instrunccion)
    datos=cursor.fetchall() #devuelve lista de tupplas.
    print(datos)
    conn.commit()
    conn.close()




