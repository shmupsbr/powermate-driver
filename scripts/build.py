"""Build a standalone executable for the current OS/architecture.

    python scripts/build.py                 # native architecture
    python scripts/build.py --arch x86_64   # macOS: Intel
    python scripts/build.py --arch arm64    # macOS: Apple Silicon
    python scripts/build.py --arch universal2

Output goes to dist/. Requires: pip install pyinstaller .
"""
import argparse
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arch", help="macOS only: x86_64, arm64 or universal2")
    args = ap.parse_args()

    if sys.platform == "win32":
        osname = "windows"
    elif sys.platform == "darwin":
        osname = "macos"
    else:
        osname = "linux"
    arch = args.arch or platform.machine().lower()
    arch = {"amd64": "x86_64", "aarch64": "arm64"}.get(arch, arch)
    name = f"powermate-driver-{osname}-{arch}"

    cmd = [sys.executable, "-m", "PyInstaller", "--onefile", "--noconfirm",
           "--name", name, "--paths", str(ROOT / "src"),
           "--collect-submodules", "powermate_driver"]
    if sys.platform == "win32":
        cmd.append("--noconsole")
    if sys.platform == "darwin" and args.arch:
        cmd += ["--target-arch", args.arch]
    cmd.append(str(ROOT / "scripts" / "powermate-driver.py"))
    print(" ".join(cmd))
    subprocess.check_call(cmd, cwd=ROOT)
    print(f"\nBuilt: dist/{name}")


if __name__ == "__main__":
    main()
