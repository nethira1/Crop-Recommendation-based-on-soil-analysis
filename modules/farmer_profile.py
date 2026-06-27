import sqlite3
from datetime import datetime

DB_FILE = "farmer_profile.db"

def init_profile_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS farmer (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        location TEXT,
        farm_size REAL,
        soil_type TEXT,
        main_crop TEXT,
        created_at TEXT
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS farmer_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        farmer_id INTEGER,
        activity_type TEXT,
        activity_data TEXT,
        timestamp TEXT
    )""")
    conn.commit()
    conn.close()

def create_farmer(name, age, location, farm_size, soil_type, main_crop):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""INSERT INTO farmer (name, age, location, farm_size, soil_type, main_crop, created_at)
                 VALUES (?, ?, ?, ?, ?, ?, ?)""",
              (name, age, location, farm_size, soil_type, main_crop, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_farmer(farmer_id=1):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM farmer WHERE id=?", (farmer_id,)).fetchone()
    conn.close()
    return dict(row) if row else None

def save_history(farmer_id, activity_type, activity_data):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""INSERT INTO farmer_history (farmer_id, activity_type, activity_data, timestamp)
                 VALUES (?, ?, ?, ?)""",
              (farmer_id, activity_type, str(activity_data), datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_history(farmer_id=1):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM farmer_history WHERE farmer_id=? ORDER BY id DESC", (farmer_id,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]

# Initialize on import
init_profile_db()
