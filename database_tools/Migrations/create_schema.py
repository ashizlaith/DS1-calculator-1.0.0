import sqlite3
from pathlib import Path

db_path = Path(__file__).resolve().parent / "data" / "ds1.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE Weapons (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    weapon_type TEXT NOT NULL,

    base_physical_dmg INTEGER NOT NULL DEFAULT 0,
    base_magic_dmg INTEGER NOT NULL DEFAULT 0,
    base_fire_dmg INTEGER NOT NULL DEFAULT 0,
    base_lightning_dmg INTEGER NOT NULL DEFAULT 0,

    scaling_str TEXT,
    scaling_dex TEXT,
    scaling_int TEXT,
    scaling_fth TEXT,

    req_str INTEGER NOT NULL DEFAULT 0,
    req_dex INTEGER NOT NULL DEFAULT 0,
    req_int INTEGER NOT NULL DEFAULT 0,
    req_fth INTEGER NOT NULL DEFAULT 0
)
""")

conn.commit()
conn.close()

print("DB initialized at:", db_path)


