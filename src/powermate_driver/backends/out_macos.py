"""Media keys on macOS via NSEvent system-defined events.
Requires: pip install pyobjc-framework-Quartz pyobjc-framework-Cocoa
and Accessibility permission for the terminal / Python."""
import Quartz
from AppKit import NSEvent

NX = {"volume_up": 0, "volume_down": 1, "mute": 7,
      "play_pause": 16, "next": 17, "previous": 18, "stop": 16}


def _post(key, down):
    flags = 0xA00 if down else 0xB00
    data1 = (key << 16) | ((0xA if down else 0xB) << 8)
    ev = NSEvent.otherEventWithType_location_modifierFlags_timestamp_windowNumber_context_subtype_data1_data2_(
        14, (0, 0), flags, 0, 0, 0, 8, data1, -1)
    Quartz.CGEventPost(0, ev.CGEvent())


class MacOutput:
    def send(self, action, times=1):
        key = NX.get(action)
        if key is None:
            return
        for _ in range(times):
            _post(key, True)
            _post(key, False)
