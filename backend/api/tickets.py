import sqlite3
from contextlib import closing
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data" / "tickets.db"
DB.parent.mkdir(exist_ok=True)

def run(sql, values=()):
    with closing(sqlite3.connect(DB)) as db, db:
        db.row_factory = sqlite3.Row
        cursor = db.execute(sql, values)
        return cursor.lastrowid, [dict(row) for row in cursor.fetchall()]

run("CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY, message TEXT, agent TEXT, status TEXT DEFAULT 'open', created TEXT DEFAULT CURRENT_TIMESTAMP)")

def create_ticket(message, agent):
    return run("INSERT INTO tickets (message, agent) VALUES (?, ?)", (message, agent))[0]

def list_tickets():
    return run("SELECT * FROM tickets ORDER BY id DESC")[1]

def close_ticket(ticket_id):
    run("UPDATE tickets SET status = 'closed' WHERE id = ?", (ticket_id,))
