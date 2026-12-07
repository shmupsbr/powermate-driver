"""Input via evdev (Linux). The kernel 'powermate' module exposes the
knob as an input device with REL_DIAL and BTN_0."""
import select

import evdev
from evdev import ecodes as e

VID, PID = 0x077D, 0x0410


class EvdevInput:
    def open(self):
        for path in evdev.list_devices():
            d = evdev.InputDevice(path)
            if d.info.vendor == VID and d.info.product == PID:
                self.dev = d
                return d.name
        raise OSError("PowerMate not found (is your user allowed to read /dev/input? see udev rule)")

    def read(self, timeout_ms):
        r, _, _ = select.select([self.dev.fd], [], [], timeout_ms / 1000)
        if not r:
            return None
        button, rot = None, 0
        for ev in self.dev.read():
            if ev.type == e.EV_REL and ev.code == e.REL_DIAL:
                rot += ev.value
            elif ev.type == e.EV_KEY and ev.code == e.BTN_0:
                button = bool(ev.value)
        return button, rot

    def close(self):
        try:
            self.dev.close()
        except Exception:
            pass
