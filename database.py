import sqlite3
from datetime import date, datetime

DB_PATH = "quranly.db"


def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_bookmarks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                surah_no INTEGER NOT NULL,
                surah_name TEXT NOT NULL,
                ayah_no INTEGER NOT NULL,
                teks_arab TEXT NOT NULL,
                terjemahan TEXT NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(user_id, surah_no, ayah_no)
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_progress (
                user_id TEXT PRIMARY KEY,
                last_surah_no INTEGER NOT NULL,
                last_surah_name TEXT NOT NULL,
                last_surah_arab TEXT NOT NULL,
                last_ayah_no INTEGER NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_favorites (
                user_id TEXT NOT NULL,
                surah_no INTEGER NOT NULL,
                PRIMARY KEY (user_id, surah_no)
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS daily_tilawah (
                user_id TEXT NOT NULL,
                tanggal TEXT NOT NULL,
                ayat_dibaca INTEGER NOT NULL DEFAULT 0,
                target_harian INTEGER NOT NULL DEFAULT 20,
                PRIMARY KEY (user_id, tanggal)
            )
            """
        )


def save_progress(user_id: str, surah_no: int, surah_name: str, surah_arab: str, ayah_no: int):
    now = datetime.now().strftime("%d %b %Y, %H:%M")
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO user_progress (user_id, last_surah_no, last_surah_name, last_surah_arab, last_ayah_no, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                last_surah_no = excluded.last_surah_no,
                last_surah_name = excluded.last_surah_name,
                last_surah_arab = excluded.last_surah_arab,
                last_ayah_no = excluded.last_ayah_no,
                updated_at = excluded.updated_at
            """,
            (user_id, surah_no, surah_name, surah_arab, ayah_no, now),
        )


def get_progress(user_id: str):
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT last_surah_no, last_surah_name, last_surah_arab, last_ayah_no, updated_at
            FROM user_progress WHERE user_id = ?
            """,
            (user_id,),
        ).fetchone()
    if not row:
        return None
    return {
        "surah_no": row[0],
        "surah_name": row[1],
        "surah_arab": row[2],
        "ayah_no": row[3],
        "updated_at": row[4],
    }


def get_daily_tilawah(user_id: str) -> dict:
    today_str = date.today().isoformat()
    with get_connection() as conn:
        row = conn.execute(
            "SELECT ayat_dibaca, target_harian FROM daily_tilawah WHERE user_id = ? AND tanggal = ?",
            (user_id, today_str),
        ).fetchone()
        if row:
            return {"ayat_dibaca": row[0], "target_harian": row[1]}

        # Ambil target terakhir user jika ada
        prev = conn.execute(
            "SELECT target_harian FROM daily_tilawah WHERE user_id = ? ORDER BY tanggal DESC LIMIT 1",
            (user_id,),
        ).fetchone()
        default_target = prev[0] if prev else 20
        conn.execute(
            "INSERT INTO daily_tilawah (user_id, tanggal, ayat_dibaca, target_harian) VALUES (?, ?, 0, ?)",
            (user_id, today_str, default_target),
        )
        return {"ayat_dibaca": 0, "target_harian": default_target}


def add_tilawah_count(user_id: str, count: int = 1):
    today_str = date.today().isoformat()
    current = get_daily_tilawah(user_id)
    new_count = max(0, current["ayat_dibaca"] + count)
    with get_connection() as conn:
        conn.execute(
            "UPDATE daily_tilawah SET ayat_dibaca = ? WHERE user_id = ? AND tanggal = ?",
            (new_count, user_id, today_str),
        )


def set_daily_target(user_id: str, target: int):
    today_str = date.today().isoformat()
    get_daily_tilawah(user_id)
    with get_connection() as conn:
        conn.execute(
            "UPDATE daily_tilawah SET target_harian = ? WHERE user_id = ? AND tanggal = ?",
            (max(1, target), user_id, today_str),
        )


def get_favorite_surahs(user_id: str) -> set:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT surah_no FROM user_favorites WHERE user_id = ?",
            (user_id,),
        ).fetchall()
    return {r[0] for r in rows}


def toggle_favorite_surah(user_id: str, surah_no: int) -> bool:
    favs = get_favorite_surahs(user_id)
    with get_connection() as conn:
        if surah_no in favs:
            conn.execute(
                "DELETE FROM user_favorites WHERE user_id = ? AND surah_no = ?",
                (user_id, surah_no),
            )
            return False
        conn.execute(
            "INSERT INTO user_favorites (user_id, surah_no) VALUES (?, ?)",
            (user_id, surah_no),
        )
        return True


def is_bookmarked(user_id: str, surah_no: int, ayah_no: int) -> bool:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT 1 FROM user_bookmarks WHERE user_id = ? AND surah_no = ? AND ayah_no = ?",
            (user_id, surah_no, ayah_no),
        ).fetchone()
    return row is not None


def toggle_bookmark(user_id: str, surah_no: int, surah_name: str, ayah_no: int, teks_arab: str, terjemahan: str):
    with get_connection() as conn:
        if is_bookmarked(user_id, surah_no, ayah_no):
            conn.execute(
                "DELETE FROM user_bookmarks WHERE user_id = ? AND surah_no = ? AND ayah_no = ?",
                (user_id, surah_no, ayah_no),
            )
            return False
        now = datetime.now().strftime("%d %b %Y")
        conn.execute(
            """
            INSERT INTO user_bookmarks (user_id, surah_no, surah_name, ayah_no, teks_arab, terjemahan, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (user_id, surah_no, surah_name, ayah_no, teks_arab, terjemahan, now),
        )
        return True


def get_bookmarks(user_id: str):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT surah_no, surah_name, ayah_no, teks_arab, terjemahan, created_at
            FROM user_bookmarks WHERE user_id = ? ORDER BY id DESC
            """,
            (user_id,),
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
