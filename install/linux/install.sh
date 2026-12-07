#!/bin/bash
set -e
cd "$(dirname "$0")/../.."
python3 -m pip install --user --upgrade . 2>/dev/null || python3 -m pip install --user --break-system-packages --upgrade .
python3 -m powermate_driver --init-config
echo "Installing udev rule (needs sudo)..."
sudo cp install/linux/99-powermate.rules /etc/udev/rules.d/
echo uinput | sudo tee /etc/modules-load.d/uinput.conf >/dev/null
sudo modprobe uinput
sudo udevadm control --reload-rules && sudo udevadm trigger
PY=$(python3 -c 'import sys;print(sys.executable)')
mkdir -p ~/.config/systemd/user
sed "s#__PYTHON__#$PY#" install/linux/powermate-driver.service > ~/.config/systemd/user/powermate-driver.service
systemctl --user daemon-reload
systemctl --user enable --now powermate-driver
echo "Done / Pronto. Unplug and replug the PowerMate if it does not respond."
echo "Desconecte e reconecte o PowerMate se ele nao responder."
