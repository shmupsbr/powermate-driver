"""Platform-independent gesture detection.

Feeds raw (button, rotation) samples and emits five events:
rotate_right, rotate_left, click, double_click, hold.
"""
import time


class GestureDetector:
    def __init__(self, emit, double_click_time=0.30, hold_time=0.60, clock=time.monotonic):
        self.emit = emit
        self.double_click_time = double_click_time
        self.hold_time = hold_time
        self.clock = clock
        self.pressed = False
        self.press_start = 0.0
        self.hold_fired = False
        self.second_press = False
        self.pending_click = None

    def feed(self, button=None, rotation=0):
        """button: True/False (None = unchanged). rotation: signed steps."""
        now = self.clock()
        if rotation > 0:
            self.emit("rotate_right", rotation)
        elif rotation < 0:
            self.emit("rotate_left", -rotation)

        if button is not None:
            if button and not self.pressed:
                self.pressed = True
                self.press_start = now
                self.hold_fired = False
                self.second_press = self.pending_click is not None
                self.pending_click = None
            elif not button and self.pressed:
                self.pressed = False
                if not self.hold_fired:
                    if self.second_press:
                        self.emit("double_click", 1)
                    else:
                        self.pending_click = now
        self.tick()

    def tick(self):
        """Call regularly (e.g. every 20-50 ms) even with no input."""
        now = self.clock()
        if self.pressed and not self.hold_fired and not self.second_press:
            if now - self.press_start >= self.hold_time:
                self.hold_fired = True
                self.emit("hold", 1)
        if self.pending_click is not None and now - self.pending_click > self.double_click_time:
            self.pending_click = None
            self.emit("click", 1)
