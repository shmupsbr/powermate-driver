"""Media keys on Windows via keybd_event."""
import ctypes

VK = {"volume_up": 0xAF, "volume_down": 0xAE, "mute": 0xAD,
      "next": 0xB0, "previous": 0xB1, "stop": 0xB2, "play_pause": 0xB3}
KEYUP = 0x0002


class WindowsOutput:
    def __init__(self):
        self.user32 = ctypes.windll.user32

    def send(self, action, times=1):
        vk = VK.get(action)
        if vk is None:
            return
        for _ in range(times):
            self.user32.keybd_event(vk, 0, 0, 0)
            self.user32.keybd_event(vk, 0, KEYUP, 0)
