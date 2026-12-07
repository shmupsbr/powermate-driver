#!/bin/bash
PLIST=~/Library/LaunchAgents/com.github.powermate-driver.plist
launchctl unload "$PLIST" 2>/dev/null; rm -f "$PLIST"
python3 -m pip uninstall -y powermate-driver
echo "Removed / Removido."
