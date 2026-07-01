import sqlite3
from datetime import datetime


def init_db():
    conn = sqlite3.connect("soc.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT,
            attack_type TEXT,
            severity TEXT,
            timestamp TEXT
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS blocked_ips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT UNIQUE
        )
    """)

    conn.commit()
    conn.close()


def insert_incident(ip, attack_type, severity):
    conn = sqlite3.connect("soc.db")
    c = conn.cursor()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    c.execute("""
        INSERT INTO incidents (ip, attack_type, severity, timestamp)
        VALUES (?, ?, ?, ?)
    """, (ip, attack_type, severity, current_time))

    conn.commit()
    conn.close()


def block_ip(ip):
    conn = sqlite3.connect("soc.db")
    c = conn.cursor()

    c.execute("INSERT OR IGNORE INTO blocked_ips (ip) VALUES (?)", (ip,))

    conn.commit()
    conn.close()


def get_incidents():
    conn = sqlite3.connect("soc.db")
    c = conn.cursor()

    # Show latest 20 attacks only
    c.execute("SELECT * FROM incidents ORDER BY id DESC LIMIT 20")
    data = c.fetchall()

    conn.close()
    return data


def get_blocked_ips():
    conn = sqlite3.connect("soc.db")
    c = conn.cursor()

    c.execute("SELECT * FROM blocked_ips")
    data = c.fetchall()

    conn.close()
    return data

def clear_all():
    conn = sqlite3.connect("soc.db")
    c = conn.cursor()

    # Delete all data
    c.execute("DELETE FROM incidents")
    c.execute("DELETE FROM blocked_ips")

    # Reset auto increment counters
    c.execute("DELETE FROM sqlite_sequence WHERE name='incidents'")
    c.execute("DELETE FROM sqlite_sequence WHERE name='blocked_ips'")

    conn.commit()
    conn.close()
#This handles database.

#| ID | IP | Attack Type | Severity | Time |