import sys


def get_output():
    if sys.platform == "win32":
        from .out_windows import WindowsOutput as O
    elif sys.platform == "darwin":
        from .out_macos import MacOutput as O
    else:
        from .out_linux import LinuxOutput as O
    return O()


def get_input():
    if sys.platform.startswith("linux"):
        from .in_evdev import EvdevInput as I
    else:
        from .in_hid import HidInput as I
    return I()
