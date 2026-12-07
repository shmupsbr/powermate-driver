"""Run:  python -m powermate_driver [--test] [--init-config]"""
import argparse
import sys
import time

from . import __version__, config
from .backends import get_input, get_output
from .gestures import GestureDetector


def main():
    ap = argparse.ArgumentParser(prog="powermate-driver")
    ap.add_argument("--test", action="store_true",
                    help="print events instead of sending keys")
    ap.add_argument("--init-config", action="store_true",
                    help="create the config file with defaults and exit")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args()

    if args.init_config:
        print(config.write_default())
        return

    cfg = config.load()
    out = None if args.test else get_output()

    def emit(gesture, count):
        action = cfg["actions"].get(gesture, "none")
        if gesture.startswith("rotate"):
            count *= cfg["steps_per_tick"]
        if args.test:
            print(f"{gesture:13s} x{count} -> {action}", flush=True)
        else:
            out.send(action, count)

    det = GestureDetector(emit, cfg["double_click_time"], cfg["hold_time"])
    inp = get_input()

    while True:
        try:
            name = inp.open()
            print(f"Connected: {name}", flush=True)
            while True:
                sample = inp.read(30)
                if sample is None:
                    det.tick()
                else:
                    det.feed(*sample)
        except KeyboardInterrupt:
            break
        except (OSError, IOError) as ex:
            print(f"{ex} - retrying in 3 s...", file=sys.stderr, flush=True)
            inp.close()
            time.sleep(3)


if __name__ == "__main__":
    main()
