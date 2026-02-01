import sqlite3

conn = sqlite3.connect("app.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

with open("doc\schema.sql") as f:
    cursor.executescript(f.read())

conn.commit()
conn.close()
