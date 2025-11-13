import sqlite3
import os

def get_connection(db_name="kopikita.db"):
    db_path = os.path.join("data", db_name)
    return sqlite3.connect(db_path)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        customer TEXT,
        product TEXT,
        quantity INTEGER,
        total REAL,
        city TEXT,
        channel TEXT
    )
    """)
    conn.commit()
    conn.close()
    print("Database siap digunakan.")
