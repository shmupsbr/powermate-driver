"""Input via hidapi (Windows and macOS)."""
import hid

VID, PID = 0x077D, 0x0410


class HidInput:
    def open(self):
        devs = [d for d in hid.enumerate(VID, PID)]
        if not devs:
            raise OSError("PowerMate not found")
        self.dev = hid.device()
        self.dev.open_path(devs[0]["path"])
        return self.dev.get_product_string() or "PowerMate"

    def read(self, timeout_ms):
        """Returns (button, rotation) or None on timeout."""
        data = self.dev.read(8, timeout_ms)
        if not data:
            return None
        # Some stacks prepend a report ID 0
        if len(data) >= 3 and data[0] == 0 and len(data) > 6:
            data = data[1:]
        button = bool(data[0] & 1)
        rot = data[1] - 256 if data[1] > 127 else data[1]
        return button, rot

    def close(self):
        try:
            self.dev.close()
        except Exception:
            pass
