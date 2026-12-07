#!/bin/bash
# PowerMate Driver - macOS installer (Intel / Apple Silicon)
set -e
cd "$(dirname "$0")"
DEST="$HOME/Library/Application Support/powermate-driver"
PLIST="$HOME/Library/LaunchAgents/com.github.powermate-driver.plist"
mkdir -p "$DEST" "$HOME/Library/LaunchAgents"
cp powermate-driver "$DEST/"
chmod +x "$DEST/powermate-driver"
xattr -dr com.apple.quarantine "$DEST/powermate-driver" 2>/dev/null || true
cat > "$PLIST" <<PL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.github.powermate-driver</string>
  <key>ProgramArguments</key><array><string>$DEST/powermate-driver</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardErrorPath</key><string>/tmp/powermate-driver.log</string>
</dict></plist>
PL
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"
echo
echo "Installed / Instalado: $DEST"
echo
echo "Allow 'powermate-driver' in System Settings > Privacy & Security:"
echo "  Input Monitoring + Accessibility"
echo "Permita 'powermate-driver' em Ajustes do Sistema > Privacidade e Seguranca:"
echo "  Monitoramento de Entrada + Acessibilidade"
open "x-apple.systempreferences:com.apple.preference.security?Privacy_ListenEvent" 2>/dev/null || true
