import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("reid.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            person_id TEXT NOT NULL,
            camera TEXT NOT NULL,
            confidence REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def log_detection(person_id, camera, confidence):
    conn = sqlite3.connect("reid.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO detections (person_id, camera, confidence, timestamp)
        VALUES (?, ?, ?, ?)
    """, (person_id, camera, confidence, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_person(person_id):
    conn = sqlite3.connect("reid.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM detections WHERE person_id = ?
        ORDER BY timestamp DESC
    """, (person_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows