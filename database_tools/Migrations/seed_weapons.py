import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
db_path = BASE_DIR / "data" / "ds1.db"
json_path = BASE_DIR / "data" / "weapons.json"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

with open(json_path, "r") as f:
    weapons = json.load(f)

for weapon in weapons:
    base = weapon.get("base_dmg", {})
    scaling = weapon.get("scaling", {})
    req = weapon.get("requirements", {})

    cursor.execute("""
        INSERT INTO Weapons (
            id,
            name,
            weapon_type,
            base_physical_dmg,
            base_magic_dmg,
            base_fire_dmg,
            base_lightning_dmg,
            scaling_str,
            scaling_dex,
            scaling_int,
            scaling_fth,
            req_str,
            req_dex,
            req_int,
            req_fth
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        weapon["id"],
        weapon["name"],
        weapon["weapon_type"],

        base.get("physical", 0),
        base.get("magic", 0),
        base.get("fire", 0),
        base.get("lightning", 0),

        scaling.get("str"),
        scaling.get("dex"),
        scaling.get("int"),
        scaling.get("fth"),

        req.get("str", 0),
        req.get("dex", 0),
        req.get("int", 0),
        req.get("fth", 0)
    ))

conn.commit()

cursor.execute("SELECT COUNT(*) FROM Weapons")
print("Rows:", cursor.fetchone()[0])

conn.close()