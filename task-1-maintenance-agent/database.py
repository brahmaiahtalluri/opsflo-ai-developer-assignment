"""SQLite storage. Queries are parameterised to prevent SQL injection."""
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).parent / "database" / "maintenance.db"


def connect():
    DB_PATH.parent.mkdir(exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.execute("""CREATE TABLE IF NOT EXISTS maintenance_complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        complaint TEXT NOT NULL,
        category TEXT NOT NULL,
        priority TEXT NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP)""")
    return connection


def save(record):
    with closing(connect()) as connection, connection:
        cursor = connection.execute(
            "INSERT INTO maintenance_complaints (complaint, category, priority) VALUES (?, ?, ?)",
            (record.complaint, record.category, record.priority))
        return cursor.lastrowid


def fetch_all():
    with closing(connect()) as connection:
        return connection.execute("SELECT * FROM maintenance_complaints ORDER BY id").fetchall()
