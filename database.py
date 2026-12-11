import sqlite3
from datetime import datetime

DB_PATH = "quranly.db"


def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS bookmarks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                surah_no INTEGER NOT NULL,
                surah_name TEXT NOT NULL,
                ayah_no INTEGER NOT NULL,
                teks_arab TEXT NOT NULL,
                terjemahan TEXT NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(surah_no, ayah_no)
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS reading_progress (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                last_surah_no INTEGER NOT NULL,
                last_surah_name TEXT NOT NULL,
                last_ayah_no INTEGER NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )


def save_progress(surah_no: int, surah_name: str, ayah_no: int):
    now = datetime.now().strftime("%d %b %Y, %H:%M")
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO reading_progress (id, last_surah_no, last_surah_name, last_ayah_no, updated_at)
            VALUES (1, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                last_surah_no = excluded.last_surah_no,
                last_surah_name = excluded.last_surah_name,
                last_ayah_no = excluded.last_ayah_no,
                updated_at = excluded.updated_at
            """,
            (surah_no, surah_name, ayah_no, now),
        )


def get_progress():
    with get_connection() as conn:
        row = conn.execute(
            "SELECT last_surah_no, last_surah_name, last_ayah_no, updated_at FROM reading_progress WHERE id = 1"
        ).fetchone()
    if not row:
        return None
    return {
        "surah_no": row[0],
        "surah_name": row[1],
        "ayah_no": row[2],
        "updated_at": row[3],
    }


def is_bookmarked(surah_no: int, ayah_no: int) -> bool:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT 1 FROM bookmarks WHERE surah_no = ? AND ayah_no = ?",
            (surah_no, ayah_no),
        ).fetchone()
    return row is not None


def toggle_bookmark(surah_no: int, surah_name: str, ayah_no: int, teks_arab: str, terjemahan: str):
    with get_connection() as conn:
        if is_bookmarked(surah_no, ayah_no):
            conn.execute(
                "DELETE FROM bookmarks WHERE surah_no = ? AND ayah_no = ?",
                (surah_no, ayah_no),
            )
            return False
        now = datetime.now().strftime("%d %b %Y")
        conn.execute(
            """
            INSERT INTO bookmarks (surah_no, surah_name, ayah_no, teks_arab, terjemahan, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (surah_no, surah_name, ayah_no, teks_arab, terjemahan, now),
        )
        return True


def get_bookmarks():
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT surah_no, surah_name, ayah_no, teks_arab, terjemahan, created_at
            FROM bookmarks ORDER BY id DESC
            """
        ).fetchall()
    return [
        {
            "surah_no": r[0],
            "surah_name": r[1],
            "ayah_no": r[2],
            "teks_arab": r[3],
            "terjemahan": r[4],
            "created_at": r[5],
        }
        for r in rows
    ]
