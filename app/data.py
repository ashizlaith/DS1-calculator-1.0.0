from pathlib import Path
import sqlite3
import json

base_dir = Path(__file__).resolve().parent.parent

while base_dir.name != "DS1_calculator":
    base_dir = base_dir.parent

db_path = base_dir / "database" / "ds1.db"
infusions_path = base_dir / "static_data" / "infusions.json"

def load_weapons_from_db():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Weapons")
    rows = cursor.fetchall()

    conn.close()
    return rows


def load_infusions():
    with open(infusions_path, "r") as f:
        return json.load(f)