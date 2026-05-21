from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path


DB_PATH = Path("weather_app.db")


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS favorite_cities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                city TEXT NOT NULL,
                country TEXT NOT NULL,
                lat REAL NOT NULL,
                lon REAL NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, city, country),
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
            """
        )


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def create_user(username: str, password: str) -> tuple[bool, str]:
    username = username.strip().lower()
    if len(username) < 3 or len(password) < 4:
        return False, "Username must have at least 3 characters and password at least 4 characters."

    try:
        with connect() as conn:
            conn.execute(
                "INSERT INTO users(username, password_hash) VALUES (?, ?)",
                (username, hash_password(password)),
            )
        return True, "Account created."
    except sqlite3.IntegrityError:
        return False, "Username already exists."


def authenticate(username: str, password: str) -> sqlite3.Row | None:
    with connect() as conn:
        return conn.execute(
            "SELECT * FROM users WHERE username = ? AND password_hash = ?",
            (username.strip().lower(), hash_password(password)),
        ).fetchone()


def add_favorite(user_id: int, city: str, country: str, lat: float, lon: float) -> None:
    with connect() as conn:
        conn.execute(
            """
            INSERT OR IGNORE INTO favorite_cities(user_id, city, country, lat, lon)
            VALUES (?, ?, ?, ?, ?)
            """,
            (user_id, city, country, lat, lon),
        )


def list_favorites(user_id: int) -> list[sqlite3.Row]:
    with connect() as conn:
        return conn.execute(
            """
            SELECT * FROM favorite_cities
            WHERE user_id = ?
            ORDER BY created_at DESC
            """,
            (user_id,),
        ).fetchall()


def delete_favorite(user_id: int, favorite_id: int) -> None:
    with connect() as conn:
        conn.execute(
            "DELETE FROM favorite_cities WHERE user_id = ? AND id = ?",
            (user_id, favorite_id),
        )


def change_password(user_id: int, current_password: str, new_password: str) -> tuple[bool, str]:
    if len(new_password) < 4:
        return False, "New password must have at least 4 characters."

    with connect() as conn:
        user = conn.execute(
            "SELECT * FROM users WHERE id = ? AND password_hash = ?",
            (user_id, hash_password(current_password)),
        ).fetchone()
        if not user:
            return False, "Current password is incorrect."

        conn.execute(
            "UPDATE users SET password_hash = ? WHERE id = ?",
            (hash_password(new_password), user_id),
        )
    return True, "Password updated."


def delete_user(user_id: int) -> None:
    with connect() as conn:
        conn.execute("DELETE FROM favorite_cities WHERE user_id = ?", (user_id,))
        conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
