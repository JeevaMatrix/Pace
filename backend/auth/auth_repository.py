"""
Auth repository — users table (SQLite for demo, same DB the rest of
PACE uses; swap DatabaseConnection for a Postgres connection in prod
and this file doesn't need to change).
"""

import hashlib
import hmac
import os
import time

from database.connection import DatabaseConnection


def _hash_password(password: str, salt: bytes = None) -> str:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
    return salt.hex() + ":" + digest.hex()


def _verify_password(password: str, stored: str) -> bool:
    try:
        salt_hex, digest_hex = stored.split(":")
        salt = bytes.fromhex(salt_hex)
        candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
        return hmac.compare_digest(candidate.hex(), digest_hex)
    except Exception:
        return False


class AuthRepository:

    def __init__(self):
        self.connection = DatabaseConnection.get_connection()
        self.cursor = self.connection.cursor()
        self._ensure_table()

    def _ensure_table(self):
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'member',
                created_at REAL NOT NULL
            )
            """
        )
        self.connection.commit()

    def get_by_email(self, email: str):
        self.cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        return self.cursor.fetchone()

    def get_by_id(self, user_id: int):
        self.cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        return self.cursor.fetchone()

    def create(self, name: str, email: str, password: str, role: str = "member"):
        password_hash = _hash_password(password)
        self.cursor.execute(
            "INSERT INTO users (name, email, password_hash, role, created_at) VALUES (?, ?, ?, ?, ?)",
            (name, email, password_hash, role, time.time()),
        )
        self.connection.commit()
        return self.get_by_id(self.cursor.lastrowid)

    def verify(self, email: str, password: str):
        row = self.get_by_email(email)
        if not row:
            return None
        if not _verify_password(password, row["password_hash"]):
            return None
        return row

    def update_name(self, user_id: int, name: str):
        self.cursor.execute("UPDATE users SET name = ? WHERE id = ?", (name, user_id))
        self.connection.commit()
        return self.get_by_id(user_id)

    def update_password(self, user_id: int, current_password: str, new_password: str) -> bool:
        """Returns False if current_password doesn't match — the route
        turns that into a 400 rather than silently no-op-ing."""
        row = self.get_by_id(user_id)
        if not row or not _verify_password(current_password, row["password_hash"]):
            return False
        self.cursor.execute(
            "UPDATE users SET password_hash = ? WHERE id = ?",
            (_hash_password(new_password), user_id),
        )
        self.connection.commit()
        return True
