import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from powermate_driver.gestures import GestureDetector


class Clock:
    t = 0.0
    def __call__(self): return self.t


def make():
    c, ev = Clock(), []
    d = GestureDetector(lambda g, n: ev.append((g, n)), 0.3, 0.6, clock=c)
    return c, d, ev


def test_rotation():
    c, d, ev = make()
    d.feed(None, 2); d.feed(None, -3)
    assert ev == [("rotate_right", 2), ("rotate_left", 3)]


def test_click():
    c, d, ev = make()
    d.feed(True); c.t = 0.1; d.feed(False)
    c.t = 0.35; d.tick(); assert ev == []
    c.t = 0.5; d.tick(); assert ev == [("click", 1)]


def test_double_click():
    c, d, ev = make()
    d.feed(True); c.t = 0.1; d.feed(False)
    c.t = 0.2; d.feed(True); c.t = 0.3; d.feed(False)
    c.t = 1.0; d.tick()
    assert ev == [("double_click", 1)]


def test_hold():
    c, d, ev = make()
    d.feed(True); c.t = 0.7; d.tick(); c.t = 1.0; d.feed(False); c.t = 2; d.tick()
    assert ev == [("hold", 1)]
