#!/bin/bash
set -e
cd "$(dirname "$0")/../.."
command -v python3 >/dev/null || { echo "Install Python 3 first: https://www.python.org/downloads/macos/"; exit 1; }
echo "Mac: $(uname -m) ($( [ "$(uname -m)" = arm64 ] && echo Apple Silicon || echo Intel ))"
python3 -m pip install --user --upgrade .
python3 -m powermate_driver --init-config
PY=$(python3 -c 'import sys;print(sys.executable)')
PLIST=~/Library/LaunchAgents/com.github.powermate-driver.plist
mkdir -p ~/Library/LaunchAgents
sed "s#__PYTHON__#$PY#" install/macos/com.github.powermate-driver.plist > "$PLIST"
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"
echo
echo "Done. Now allow Python in System Settings > Privacy & Security:"
echo "  - Input Monitoring   - Accessibility"
echo "Pronto. Agora permita o Python em Ajustes do Sistema > Privacidade e Seguranca:"
echo "  - Monitoramento de Entrada   - Acessibilidade"
