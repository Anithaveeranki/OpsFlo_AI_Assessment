
import sqlite3
from pathlib import Path
from datetime import datetime

# Store the database in the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "maintenance.db"


def get_connection():
    """Create a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)


def initialize_database():
    """Create the maintenance_requests table if it does not exist."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS maintenance_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                recommendation TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


def save_complaint(complaint, category, priority, recommendation):
    """Save a processed maintenance complaint."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        created_at = datetime.now().isoformat(timespec="seconds")

        cursor.execute("""
            INSERT INTO maintenance_requests
            (complaint, category, priority, recommendation, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            complaint,
            category,
            priority,
            recommendation,
            created_at
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_all_complaints():
    """Retrieve all saved maintenance complaints."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, complaint, category, priority,
                   recommendation, created_at
            FROM maintenance_requests
            ORDER BY id DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()
