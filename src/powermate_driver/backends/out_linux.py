"""Media keys on Linux via a uinput virtual keyboard (works on X11 and Wayland)."""
from evdev import UInput, ecodes as e

KEYS = {"volume_up": e.KEY_VOLUMEUP, "volume_down": e.KEY_VOLUMEDOWN,
        "mute": e.KEY_MUTE, "play_pause": e.KEY_PLAYPAUSE,
        "next": e.KEY_NEXTSONG, "previous": e.KEY_PREVIOUSSONG,
        "stop": e.KEY_STOPCD}


class LinuxOutput:
    def __init__(self):
        self.ui = UInput({e.EV_KEY: list(KEYS.values())}, name="powermate-driver")

    def send(self, action, times=1):
        key = KEYS.get(action)
        if key is None:
            return
        for _ in range(times):
            self.ui.write(e.EV_KEY, key, 1)
            self.ui.write(e.EV_KEY, key, 0)
            self.ui.syn()
