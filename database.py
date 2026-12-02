import os
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(os.environ.get("DATABASE_PATH", Path(__file__).resolve().parent / "tasks.db"))

def get_connection():
    """Membuka koneksi SQLite dan mengaktifkan akses kolom berdasarkan nama."""
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    """Membuat tabel tasks jika belum tersedia."""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                due_date TEXT,
                status TEXT NOT NULL DEFAULT 'Belum Dikerjakan',
                created_at TEXT NOT NULL
            )
        """)
