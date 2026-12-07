# powermate-driver

**English** · [Português](README.pt-BR.md)

User-space driver for the **Griffin PowerMate USB** knob (VID `077D`, PID `0410`) on **Windows, macOS and Linux**.
Griffin's official software no longer works on modern systems; this brings the knob back to life.

## Gestures

| Gesture | Default action |
|---|---|
| Rotate right | Volume up |
| Rotate left | Volume down |
| Click | Mute |
| Double click | Next track |
| Press & hold | Play / pause |

Every gesture can be remapped (see [Configuration](#configuration)).

## Install

### Windows
1. Download or clone this repository.
2. Double-click `install\windows\install.bat`.
   It installs Python (via winget) if needed, installs the driver, and makes it start with Windows.

### macOS (Intel and Apple Silicon)
Works on both Intel (`x86_64`) and Apple Silicon (`arm64`, M1/M2/M3/M4) Macs; the installer detects which one you have.

```bash
./install/macos/install.sh
```
Then go to **System Settings → Privacy & Security** and allow Python in **Input Monitoring** and **Accessibility**.

### Linux
```bash
./install/linux/install.sh
```
This installs a udev rule (needs `sudo`), enables the `uinput` module, and starts a systemd user service.
Unplug and replug the knob afterwards.

## Standalone builds

Ready-made executables (no Python needed) are built by GitHub Actions when you push a tag like `v1.0.0`:

| File | System |
|---|---|
| `powermate-driver-windows-x86_64.exe` | Windows |
| `powermate-driver-macos-x86_64` | macOS Intel |
| `powermate-driver-macos-arm64` | macOS Apple Silicon |
| `powermate-driver-linux-x86_64` | Linux PC |
| `powermate-driver-linux-arm64` | Linux ARM (e.g. Raspberry Pi) |

To build one yourself: `pip install pyinstaller .` then `python scripts/build.py` (on macOS add `--arch x86_64`, `--arch arm64` or `--arch universal2`).
A build has to be made on the system it is for.

## Test mode

Prints gestures instead of sending keys — useful to check that the knob is detected:

```bash
python -m powermate_driver --test
```
On Windows you can also double-click `install\windows\test.bat`.

## Configuration

Create the config file with defaults:

```bash
python -m powermate_driver --init-config
```

It prints the file path:

| OS | Path |
|---|---|
| Windows | `%APPDATA%\powermate\config.json` |
| macOS | `~/Library/Application Support/powermate/config.json` |
| Linux | `~/.config/powermate/config.json` |

```json
{
  "actions": {
    "rotate_right": "volume_up",
    "rotate_left": "volume_down",
    "click": "mute",
    "double_click": "next",
    "hold": "play_pause"
  },
  "steps_per_tick": 1,
  "double_click_time": 0.30,
  "hold_time": 0.60
}
```

Available actions: `volume_up`, `volume_down`, `mute`, `play_pause`, `next`, `previous`, `stop`, `none`.

- `steps_per_tick` — how many volume steps per knob tick.
- `double_click_time` — max seconds between two clicks for a double click. A single click fires only after this delay.
- `hold_time` — seconds held before "press & hold" fires.

Restart the driver after editing (log out and back in, or restart the service).

## How it works

| | Input | Output |
|---|---|---|
| Windows | hidapi | `keybd_event` media keys |
| macOS | hidapi | `NSEvent` system-defined media keys |
| Linux | evdev (kernel `powermate` module) | uinput virtual keyboard |

Gesture detection (`src/powermate_driver/gestures.py`) is shared and covered by tests:

```bash
python -m pytest tests
```

Technical details: [docs/PROTOCOL.md](docs/PROTOCOL.md).

## Uninstall

- Windows: `install\windows\uninstall.bat`
- macOS: `./install/macos/uninstall.sh`
- Linux: `./install/linux/uninstall.sh`

## Troubleshooting

- **"PowerMate not found"** — replug the knob; try another USB port; run test mode.
- **Linux: permission denied** — make sure the udev rule is installed and replug the knob.
- **macOS: nothing happens** — check the Input Monitoring and Accessibility permissions.
- The blue LED is not controlled yet.

## License

MIT
