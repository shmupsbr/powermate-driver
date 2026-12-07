#!/bin/bash
systemctl --user disable --now powermate-driver 2>/dev/null
rm -f ~/.config/systemd/user/powermate-driver.service
sudo rm -f /etc/udev/rules.d/99-powermate.rules /etc/modules-load.d/uinput.conf
python3 -m pip uninstall -y powermate-driver 2>/dev/null || python3 -m pip uninstall -y --break-system-packages powermate-driver
echo "Removed / Removido."
