import sqlite3

DB = "bridge_inspections.db"

def create_database():

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS inspections (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        bridge_name TEXT,

        bridge_ref TEXT,

        inspector TEXT,

        inspection_date TEXT,

        element TEXT,

        defect TEXT,

        severity INTEGER,

        extent TEXT,

        notes TEXT,

        photo TEXT,

        priority TEXT

    )

    """)

    conn.commit()
    conn.close()


def save_record(data):

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO inspections (

        bridge_name,
        bridge_ref,
        inspector,
        inspection_date,
        element,
        defect,
        severity,
        extent,
        notes,
        photo,
        priority

    )

    VALUES (?,?,?,?,?,?,?,?,?,?,?)

    """, data)

    conn.commit()
    conn.close()