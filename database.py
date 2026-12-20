import sqlite3
import json
from datetime import datetime

DB_NAME = "cyberguard.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target_url TEXT NOT NULL,
            scan_date TEXT NOT NULL,
            overall_score INTEGER,
            findings_json TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_scan(target_url: str, overall_score: int, findings: list) -> int:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    scan_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO scans (target_url, scan_date, overall_score, findings_json) VALUES (?, ?, ?, ?)",
        (target_url, scan_date, overall_score, json.dumps(findings)),
    )
    scan_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return scan_id


def get_history() -> list:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, target_url, scan_date, overall_score FROM scans ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return [
        {"id": r[0], "target_url": r[1], "scan_date": r[2], "overall_score": r[3]}
        for r in rows
    ]


def get_scan_by_id(scan_id: int) -> dict | None:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, target_url, scan_date, overall_score, findings_json FROM scans WHERE id = ?",
        (scan_id,),
    )
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    return {
        "id": row[0],
        "target_url": row[1],
        "scan_date": row[2],
        "overall_score": row[3],
        "findings": json.loads(row[4]),
    }