#!/bin/bash
PLIST="$HOME/Library/LaunchAgents/com.github.powermate-driver.plist"
launchctl unload "$PLIST" 2>/dev/null
rm -f "$PLIST"
rm -rf "$HOME/Library/Application Support/powermate-driver"
echo "Removed / Removido."
