import sqlite3

def get_db():
    conn = sqlite3.connect("ponto.db")
    conn.row_factory = sqlite3.Row
    return conn
