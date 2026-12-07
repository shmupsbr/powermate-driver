"""Build standalone executables for the current OS into dist/.

    python scripts/build.py                 # native architecture
    python scripts/build.py --arch x86_64   # macOS only (needs a universal2 Python)

Produces:
  dist/powermate-driver[.exe]        background driver (no console on Windows)
  dist/powermate-driver-test[.exe]   console version for --test (Windows only)
Requires: pip install pyinstaller .
"""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRY = str(ROOT / "scripts" / "powermate-driver.py")


def pyinstaller(name, extra):
    cmd = [sys.executable, "-m", "PyInstaller", "--onefile", "--noconfirm", "--clean",
           "--name", name, "--paths", str(ROOT / "src"),
           "--collect-submodules", "powermate_driver"] + extra + [ENTRY]
    print(" ".join(cmd), flush=True)
    subprocess.check_call(cmd, cwd=ROOT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arch", help="macOS only: x86_64, arm64 or universal2")
    args = ap.parse_args()
    extra = ["--target-arch", args.arch] if (sys.platform == "darwin" and args.arch) else []
    if sys.platform == "win32":
        pyinstaller("powermate-driver", ["--noconsole"])
        pyinstaller("powermate-driver-test", [])
    else:
        pyinstaller("powermate-driver", extra)


if __name__ == "__main__":
    main()
