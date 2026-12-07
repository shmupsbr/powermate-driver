#!/bin/bash
systemctl --user disable --now powermate-driver 2>/dev/null
rm -f ~/.config/systemd/user/powermate-driver.service ~/.local/bin/powermate-driver
sudo rm -f /etc/udev/rules.d/99-powermate.rules /etc/modules-load.d/uinput.conf
echo "Removed / Removido."
