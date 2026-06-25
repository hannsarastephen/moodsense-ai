"""
db.py - all SQLite access for the Sentiment Analyzer app.
"""

import sqlite3
import os
from contextlib import contextmanager

DB_PATH = os.path.join(os.path.dirname(__file__), "sentiment.db")


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message TEXT NOT NULL,
                result TEXT NOT NULL,
                confidence REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_message(message, result, confidence):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO messages (message, result, confidence) VALUES (?, ?, ?)",
            (message, result, confidence),
        )


def get_all_messages(search=None):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        if search:
            cursor = conn.execute(
                "SELECT * FROM messages WHERE message LIKE ? ORDER BY created_at DESC",
                (f"%{search}%",),
            )
        else:
            cursor = conn.execute("SELECT * FROM messages ORDER BY created_at DESC")
        return [dict(row) for row in cursor.fetchall()]


def delete_message(message_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM messages WHERE id = ?", (message_id,))


def get_stats():
    with get_connection() as conn:
        total = conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
        positive = conn.execute("SELECT COUNT(*) FROM messages WHERE result = 'Positive'").fetchone()[0]
        negative = conn.execute("SELECT COUNT(*) FROM messages WHERE result = 'Negative'").fetchone()[0]
        neutral = total - positive - negative

        def pct(n):
            return round((n / total) * 100, 1) if total else 0

        return {
            "total": total,
            "positive": positive,
            "negative": negative,
            "neutral": neutral,
            "positive_pct": pct(positive),
            "negative_pct": pct(negative),
            "neutral_pct": pct(neutral),
        }
