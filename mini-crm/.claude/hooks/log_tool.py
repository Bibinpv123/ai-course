"""
log_tool.py — a Claude Code hook.
Runs just before Claude uses any tool, and adds one line to tool-log.txt:
    time | tool name | tool input

It only writes a log line. It never blocks a tool, even if something goes wrong.
"""

import json
import os
import sys
from datetime import datetime

MAX_INPUT_CHARS = 2000  # stop one huge input (like a whole file) from filling the log


def main():
    try:
        event = json.load(sys.stdin)  # Claude Code sends details of the tool call here
        tool = event.get("tool_name", "unknown")
        tool_input = json.dumps(event.get("tool_input", {}), ensure_ascii=False)
        if len(tool_input) > MAX_INPUT_CHARS:
            tool_input = tool_input[:MAX_INPUT_CHARS] + " …(cut short)"

        project = os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or "."
        log_file = os.path.join(project, "tool-log.txt")
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(log_file, "a", encoding="utf-8") as f:
            f.write(f"{time} | {tool} | {tool_input}\n")
    except Exception:
        pass  # logging must never get in the way of Claude's work
    sys.exit(0)  # 0 = "all fine, carry on with the tool call"


if __name__ == "__main__":
    main()
