"""
===========================================================
FILE: utils/database.py
PURPOSE: SQLite database for user registration, login,
         and storing prediction reports per user.
===========================================================
"""

import sqlite3
import os
import hashlib
from datetime import datetime

# Database file path
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database", "medipredict.db")


def get_db():
    """Get a database connection."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Access columns by name
    return conn


def init_db():
    """Create tables if they don't exist."""
    conn = get_db()
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Reports table – stores every prediction
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            disease TEXT NOT NULL,
            confidence REAL NOT NULL,
            symptoms TEXT NOT NULL,
            precautions TEXT NOT NULL,
            doctor TEXT NOT NULL,
            pdf_filename TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password):
    """Simple SHA-256 password hashing."""
    return hashlib.sha256(password.encode()).hexdigest()


def register_user(name, email, password):
    """
    Register a new user. Returns (success, message).
    """
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hash_password(password))
        )
        conn.commit()
        return True, "Registration successful!"
    except sqlite3.IntegrityError:
        return False, "Email already registered. Please login."
    finally:
        conn.close()


def login_user(email, password):
    """
    Validate login credentials.
    Returns user row dict or None.
    """
    conn = get_db()
    user = conn.execute(
        "SELECT * FROM users WHERE email = ? AND password = ?",
        (email, hash_password(password))
    ).fetchone()
    conn.close()
    return dict(user) if user else None


def get_user_by_id(user_id):
    """Get user details by ID."""
    conn = get_db()
    user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()
    return dict(user) if user else None


def save_report(user_id, disease, confidence, symptoms, precautions, doctor, pdf_filename=None):
    """Save a prediction report for a user."""
    import json
    conn = get_db()
    conn.execute(
        """INSERT INTO reports
           (user_id, disease, confidence, symptoms, precautions, doctor, pdf_filename)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (user_id, disease, confidence,
         json.dumps(symptoms), json.dumps(precautions), json.dumps(doctor), pdf_filename)
    )
    conn.commit()
    conn.close()


def get_user_reports(user_id):
    """Get all reports for a user, newest first."""
    import json
    conn = get_db()
    rows = conn.execute(
        "SELECT * FROM reports WHERE user_id = ? ORDER BY created_at DESC",
        (user_id,)
    ).fetchall()
    conn.close()

    reports = []
    for r in rows:
        reports.append({
            "id": r["id"],
            "disease": r["disease"],
            "confidence": r["confidence"],
            "symptoms": json.loads(r["symptoms"]),
            "precautions": json.loads(r["precautions"]),
            "doctor": json.loads(r["doctor"]),
            "pdf_filename": r["pdf_filename"],
            "created_at": r["created_at"]
        })
    return reports
