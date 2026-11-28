#!/bin/bash
# schedule_on.sh — makes run.sh run every day at 2:27 am on this Mac (using launchd).
# Run once:  bash schedule_on.sh
# To stop:   bash schedule_off.sh

set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
LABEL="com.bibin.ai-briefing"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
LOG="$HOME/Library/Logs/ai-briefing.log"

# The 2:27 am job doesn't open Terminal, so it can't find 'claude' by itself.
# We save the same search path that Terminal uses right now.
if ! command -v claude >/dev/null 2>&1; then
  echo "Can't find 'claude'. Install Claude Code first:  npm install -g @anthropic-ai/claude-code"
  exit 1
fi

mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"

cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>$LABEL</string>

  <key>ProgramArguments</key>
  <array>
    <string>/bin/bash</string>
    <string>$HERE/run.sh</string>
  </array>

  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key>
    <integer>2</integer>
    <key>Minute</key>
    <integer>27</integer>
  </dict>

  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key>
    <string>$PATH</string>
  </dict>

  <key>StandardOutPath</key>
  <string>$LOG</string>
  <key>StandardErrorPath</key>
  <string>$LOG</string>
</dict>
</plist>
EOF

# Remove an older copy of the schedule (if any), then switch the new one on
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"

echo "Scheduled! run.sh will run every day at 2:27 am."
echo "Notes from each run are saved in: $LOG"
echo "To test it now:   launchctl kickstart gui/$(id -u)/$LABEL"
echo "To turn it off:   bash schedule_off.sh"
