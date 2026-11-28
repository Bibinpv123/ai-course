#!/bin/bash
# schedule_off.sh — stops the 2:27 am briefing.
# Run:  bash schedule_off.sh
# Your scripts, news.json and briefing.md are NOT touched.

LABEL="com.bibin.ai-briefing"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"

launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true   # switch the schedule off
rm -f "$PLIST"                                                 # remove the schedule file

echo "The 2:27 am briefing is turned off."
echo "To turn it back on:  bash schedule_on.sh"
