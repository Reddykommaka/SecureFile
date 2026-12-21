
import sqlite3
from pathlib import Path

DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "instance"
    / "activity.db"
)


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operation TEXT NOT NULL,
                filename TEXT NOT NULL,
                file_size INTEGER NOT NULL,
                status TEXT NOT NULL,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def log_activity(operation, filename, file_size, status):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO activities
            (operation, filename, file_size, status)
            VALUES (?, ?, ?, ?)
        """, (operation, filename, file_size, status))


def get_activities():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row

        return conn.execute("""
            SELECT * FROM activities
            ORDER BY id DESC
            LIMIT 50
        """).fetchall()
