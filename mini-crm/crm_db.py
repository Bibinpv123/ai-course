"""
crm_db.py — everything that reads or writes the leads database (leads.db).
The MCP server (server.py) calls these functions; they know nothing about MCP.
"""

import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

# leads.db lives next to this file, no matter where the server is started from
DEFAULT_DB = Path(__file__).resolve().parent / "leads.db"

STATUSES = ("new", "contacted", "qualified", "won", "lost")


class CRMError(ValueError):
    """A friendly error message for the person using the CRM."""


def _now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def connect(db_path=DEFAULT_DB):
    """Open the database, creating the leads table the first time."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # rows behave like dictionaries
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS leads (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT NOT NULL,
            company    TEXT,
            email      TEXT,
            phone      TEXT,
            status     TEXT NOT NULL DEFAULT 'new',
            notes      TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )
    return conn


@contextmanager
def session(db_path=DEFAULT_DB):
    """Open the database for one job, then always close it."""
    conn = connect(db_path)
    try:
        yield conn
    finally:
        conn.close()


def _get(conn, lead_id):
    row = conn.execute("SELECT * FROM leads WHERE id = ?", (lead_id,)).fetchone()
    return dict(row) if row else None


def add_lead(conn, name, company=None, email=None, phone=None, notes=None, allow_duplicate=False):
    """Save a new lead with status 'new'. Refuses a second lead with the same email
    unless allow_duplicate is True."""
    name = (name or "").strip()
    if not name:
        raise CRMError("A lead needs a name.")
    email = email.strip().lower() if email else None

    if email and not allow_duplicate:
        existing = conn.execute("SELECT * FROM leads WHERE email = ?", (email,)).fetchone()
        if existing:
            return {"added": False,
                    "message": f"A lead with email {email} already exists (id {existing['id']}). "
                               "Nothing was added. Use allow_duplicate=true to add it anyway.",
                    "existing_lead": dict(existing)}

    now = _now()
    cur = conn.execute(
        "INSERT INTO leads (name, company, email, phone, status, notes, created_at, updated_at) "
        "VALUES (?, ?, ?, ?, 'new', ?, ?, ?)",
        (name, company, email, phone, notes, now, now),
    )
    conn.commit()
    return {"added": True, "lead": _get(conn, cur.lastrowid)}


def find_lead(conn, query="", status=None, limit=20):
    """Search name, company and email (part of a word is fine). Optionally filter by status."""
    if status and status not in STATUSES:
        raise CRMError(f"Unknown status '{status}'. Use one of: {', '.join(STATUSES)}.")
    limit = max(1, min(int(limit), 20))

    sql = "SELECT * FROM leads WHERE 1=1"
    params = []
    if query and query.strip():
        like = f"%{query.strip()}%"
        sql += " AND (name LIKE ? OR company LIKE ? OR email LIKE ?)"
        params += [like, like, like]
    if status:
        sql += " AND status = ?"
        params.append(status)
    sql += " ORDER BY updated_at DESC, id DESC LIMIT ?"
    params.append(limit)

    return [dict(r) for r in conn.execute(sql, params).fetchall()]


def update_status(conn, lead_id, status, note=None):
    """Change a lead's status, optionally adding a dated note."""
    if status not in STATUSES:
        raise CRMError(f"Unknown status '{status}'. Use one of: {', '.join(STATUSES)}.")
    lead = _get(conn, lead_id)
    if not lead:
        raise CRMError(f"No lead with id {lead_id}.")

    now = _now()
    notes = lead["notes"] or ""
    if note and note.strip():
        line = f"[{now}] {lead['status']} → {status}: {note.strip()}"
        notes = f"{notes}\n{line}" if notes else line

    conn.execute(
        "UPDATE leads SET status = ?, notes = ?, updated_at = ? WHERE id = ?",
        (status, notes or None, now, lead_id),
    )
    conn.commit()
    return _get(conn, lead_id)
