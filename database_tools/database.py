import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BD_PATH = BASE_DIR / "data" / "ds1.db"

def get_connection():
    return sqlite3.connect(BD_PATH)

