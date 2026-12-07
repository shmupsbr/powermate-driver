#!/bin/bash
# PowerMate Driver - Linux installer
set -e
cd "$(dirname "$0")"
mkdir -p ~/.local/bin ~/.config/systemd/user
install -m 755 powermate-driver ~/.local/bin/powermate-driver
echo "Installing udev rule (sudo)..."
sudo install -m 644 99-powermate.rules /etc/udev/rules.d/99-powermate.rules
echo uinput | sudo tee /etc/modules-load.d/uinput.conf >/dev/null
sudo modprobe uinput || true
sudo udevadm control --reload-rules && sudo udevadm trigger
cat > ~/.config/systemd/user/powermate-driver.service <<SVC
[Unit]
Description=Griffin PowerMate driver

[Service]
ExecStart=%h/.local/bin/powermate-driver
Restart=always
RestartSec=3

[Install]
WantedBy=default.target
SVC
systemctl --user daemon-reload
systemctl --user enable --now powermate-driver
echo "Done / Pronto. Replug the PowerMate if needed / Reconecte o PowerMate se precisar."
