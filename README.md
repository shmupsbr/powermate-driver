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

## Ready-made packages

Download from [Releases](https://github.com/shmupsbr/powermate-driver/releases) — no Python needed:

| System | File | How to install |
|---|---|---|
| Windows | `*-windows-x64-setup.exe` | Run it |
| Windows (portable) | `*-windows-x64-portable.zip` | Unzip, run `powermate-driver.exe` |
| macOS Apple Silicon (M1–M4) | `*-macos-arm64.zip` | Unzip, right-click `install.command` → Open |
| macOS Intel | `*-macos-intel.zip` | Unzip, right-click `install.command` → Open |
| Linux x64 | `*-linux-x64.tar.gz` | Extract, run `./install.sh` |
| Linux ARM64 (Raspberry Pi) | `*-linux-arm64.tar.gz` | Extract, run `./install.sh` |

The packages are not code-signed, so Windows SmartScreen and macOS Gatekeeper may warn the first time.

Packages are built by GitHub Actions for every tag `v*`. To build locally: `pip install pyinstaller .`, `python scripts/build.py`, `python scripts/package.py --version 1.0.0 --name <system>`.

## Install from source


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
