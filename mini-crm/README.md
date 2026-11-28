# Mini CRM (MCP server)

A small CRM for keeping track of sales leads, that Claude can use directly.
You talk to Claude in plain words ("Add Priya from Infosys as a lead"), and Claude
uses this server's tools to save, find and update leads.

Leads are stored in **leads.db**, a single SQLite database file in this folder.
It's created automatically the first time you add a lead.

## The 3 tools

| Tool | What it does | Example request to Claude |
|---|---|---|
| `add_lead` | Saves a new lead (status starts as **new**). Won't add a second lead with the same email unless you confirm. | "Add Priya Nair from Infosys, priya@example.com" |
| `find_lead` | Searches by part of a name, company or email, and can filter by status. | "Find leads at Infosys" / "Show all qualified leads" |
| `update_status` | Moves a lead along and can add a dated note. | "Mark Priya as contacted — she's interested" |

Statuses: **new → contacted → qualified → won** or **lost**.

## Files

| File | What it is |
|---|---|
| `server.py` | The MCP server: the 3 tools Claude can use. |
| `crm_db.py` | The code that reads and writes leads.db. |
| `test_crm.py` | Automatic checks for crm_db.py. |
| `leads.db` | Your leads (created on first use, not uploaded to GitHub). |
| `.claude/settings.json` | Tells Claude Code to run the logging hook before every tool it uses. |
| `.claude/hooks/log_tool.py` | The hook: writes one line per tool use to tool-log.txt. |
| `tool-log.txt` | The log itself (created automatically, not uploaded to GitHub). |

## One-time setup (Mac)

1. **Install uv**, a small tool that gets the right Python and libraries for you:
   ```
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
   Close and reopen Terminal afterwards.

2. **Connect the server to Claude Code.** In Terminal, go into the mini-crm folder
   (type `cd ` then drag the folder into the Terminal window and press Enter), then run:
   ```
   claude mcp add mini-crm -- uv run --python 3.12 --with "mcp>=2" "$PWD/server.py"
   ```

3. **Check it's connected:**
   ```
   claude mcp list
   ```
   You should see `mini-crm` marked as connected.

## Use it

Start Claude Code in the mini-crm folder (`claude`) and ask in plain words:
- "Add Arjun Menon from TCS as a lead"
- "Find leads with Infosys"
- "Move lead 1 to qualified, note: wants a demo next week"

Claude will ask your permission the first time it uses each tool.

## Tool log

Every time Claude uses a tool in this folder, a line is added to **tool-log.txt**:
```
2026-11-29 03:14:02 | mcp__mini-crm__add_lead | {"name": "Ravi", ...}
```
It's a simple way to see exactly what Claude did. Because it can include lead details,
it's kept off GitHub (see `.gitignore`). You can delete the file any time; a new one starts automatically.

## Check it works

- **Automatic tests** (no setup needed):
  ```
  python3 test_crm.py
  ```
  Every line should end in `ok`.
- **Try the tools by clicking** with the MCP Inspector (opens in your browser):
  ```
  npx @modelcontextprotocol/inspector uv run --python 3.12 --with "mcp>=2" server.py
  ```

## Turn it off

```
claude mcp remove mini-crm
```
This only disconnects it from Claude. Your leads.db stays where it is.
