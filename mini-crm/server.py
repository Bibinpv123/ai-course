"""
server.py — the Mini CRM MCP server.
Gives Claude three tools: add_lead, find_lead and update_status.
Leads are stored in leads.db (SQLite) next to this file.

Run (Claude Code starts it for you once it's added — see README.md):
    uv run --python 3.12 --with "mcp>=2" server.py
"""

from typing import Literal

from contextlib import contextmanager

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

import crm_db

Status = Literal["new", "contacted", "qualified", "won", "lost"]

mcp = MCPServer(
    "mini-crm",
    instructions=(
        "A small CRM for sales leads. Statuses move new → contacted → qualified → won or lost. "
        "Use find_lead to get a lead's id before calling update_status."
    ),
)


@contextmanager
def crm():
    """Open the database for one tool call, and pass friendly errors on to Claude."""
    try:
        with crm_db.session() as conn:
            yield conn
    except crm_db.CRMError as problem:
        raise ToolError(str(problem)) from problem


@mcp.tool()
def add_lead(
    name: str,
    company: str | None = None,
    email: str | None = None,
    phone: str | None = None,
    notes: str | None = None,
    allow_duplicate: bool = False,
) -> dict:
    """Add a new sales lead. It starts with status 'new'.
    If a lead with the same email already exists, nothing is added and the existing
    lead is returned instead — only set allow_duplicate=true if the user confirms."""
    with crm() as conn:
        return crm_db.add_lead(conn, name, company, email, phone, notes, allow_duplicate)


@mcp.tool()
def find_lead(query: str = "", status: Status | None = None, limit: int = 20) -> list[dict]:
    """Search leads by part of their name, company or email (case doesn't matter).
    Leave query empty to list everyone. Optionally filter by status. Returns up to 20 leads,
    most recently updated first."""
    with crm() as conn:
        return crm_db.find_lead(conn, query, status, limit)


@mcp.tool()
def update_status(lead_id: int, status: Status, note: str | None = None) -> dict:
    """Change a lead's status (new, contacted, qualified, won, lost).
    An optional note is added to the lead's notes with today's date and the change."""
    with crm() as conn:
        return crm_db.update_status(conn, lead_id, status, note)


if __name__ == "__main__":
    mcp.run()  # talks to Claude over stdio (standard input/output)
