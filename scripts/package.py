"""Wrap the built executables into release packages in release/.

    python scripts/package.py --version 1.0.0 --name windows-x64

Windows -> Inno Setup installer (.exe) + portable .zip
macOS   -> .zip with install.command / uninstall.command
Linux   -> .tar.gz with install.sh / uninstall.sh
"""
import argparse
import os
import shutil
import stat
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUT = ROOT / "release"
PKG = ROOT / "packaging"


def add_exec(path):
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def stage(name, files):
    d = OUT / "stage" / name
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    for src, dst in files:
        shutil.copy2(src, d / dst)
    for doc in ("README.md", "README.pt-BR.md", "LICENSE"):
        shutil.copy2(ROOT / doc, d / doc)
    return d


def zip_dir(d, target):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(d.rglob("*")):
            info = zipfile.ZipInfo.from_file(p, Path(d.name) / p.relative_to(d))
            if p.is_file():
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (p.stat().st_mode & 0xFFFF) << 16
                z.writestr(info, p.read_bytes())
    print("->", target)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True)
    ap.add_argument("--name", required=True, help="e.g. windows-x64, macos-arm64, linux-x64")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    base = f"powermate-driver-{a.version}-{a.name}"

    if sys.platform == "win32":
        d = stage(base, [(DIST / "powermate-driver.exe", "powermate-driver.exe"),
                         (DIST / "powermate-driver-test.exe", "powermate-driver-test.exe")])
        zip_dir(d, OUT / f"{base}-portable.zip")
        iscc = shutil.which("iscc") or r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
        subprocess.check_call([iscc, f"/DAppVersion={a.version}", f"/DSrcDir={d}",
                               f"/DOutDir={OUT}", f"/DOutName={base}-setup",
                               str(PKG / "windows" / "powermate.iss")])
    elif sys.platform == "darwin":
        d = stage(base, [(DIST / "powermate-driver", "powermate-driver"),
                         (PKG / "macos" / "install.command", "install.command"),
                         (PKG / "macos" / "uninstall.command", "uninstall.command")])
        for f in ("powermate-driver", "install.command", "uninstall.command"):
            add_exec(d / f)
        zip_dir(d, OUT / f"{base}.zip")
    else:
        d = stage(base, [(DIST / "powermate-driver", "powermate-driver"),
                         (PKG / "linux" / "install.sh", "install.sh"),
                         (PKG / "linux" / "uninstall.sh", "uninstall.sh"),
                         (ROOT / "install" / "linux" / "99-powermate.rules", "99-powermate.rules")])
        for f in ("powermate-driver", "install.sh", "uninstall.sh"):
            add_exec(d / f)
        target = OUT / f"{base}.tar.gz"
        with tarfile.open(target, "w:gz") as t:
            t.add(d, arcname=base)
        print("->", target)
    shutil.rmtree(OUT / "stage")


if __name__ == "__main__":
    main()
