"""Looks at what this computer has and what is missing. It installs nothing.

python doctor.py
"""
import importlib.util
import platform
import shutil
import subprocess
import sys
from pathlib import Path

SYSTEM = platform.system()
INSTALL = {
    "Windows": {"Blender": "winget install -e --id BlenderFoundation.Blender", "ffmpeg": "winget install -e --id Gyan.FFmpeg"},
    "Darwin": {"Blender": "brew install --cask blender", "ffmpeg": "brew install ffmpeg"},
    "Linux": {"Blender": "sudo snap install blender --classic", "ffmpeg": "sudo apt install ffmpeg"},
}
PLACES = {
    "Windows": ("C:/Program Files", "Blender Foundation/*/blender.exe"),
    "Darwin": ("/Applications", "Blender*.app/Contents/MacOS/Blender"),
    "Linux": ("/snap/bin", "blender"),
}


def find_blender():
    """Full path of the newest Blender, or None."""
    if on_path := shutil.which("blender"):
        return on_path
    top, what = PLACES.get(SYSTEM, PLACES["Linux"])
    found = sorted(Path(top).glob(what), key=lambda p: [int(n) for n in "".join(c if c.isdigit() else " " for c in str(p.parent)).split()])
    return str(found[-1]) if found else None


def first_line(*cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=60).stdout.strip()
        return out.splitlines()[0] if out else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def main():
    missing = []
    how = INSTALL.get(SYSTEM, INSTALL["Linux"])

    def say(name, good, note, fix="", needed="now"):
        print(f"{'OK     ' if good else 'MISSING'} {name}: {note}")
        if not good:
            missing.append((name, fix, needed))

    say("Python", sys.version_info >= (3, 10), platform.python_version(), "install Python 3.12")
    blender = find_blender()
    version = first_line(blender, "--version") if blender else ""
    number = version.split()[1] if len(version.split()) > 1 else "0"
    say("Blender 5", int(number.split(".")[0]) >= 5, f"{number} at {blender}" if blender else "not found", how["Blender"])
    say("ffmpeg", bool(shutil.which("ffmpeg")), shutil.which("ffmpeg") or "not found", how["ffmpeg"], "for the extras")
    for module, package in (("numpy", "numpy"), ("PIL", "pillow"), ("cv2", "opencv-python")):
        has = importlib.util.find_spec(module) is not None
        say(package, has, "installed" if has else "not found", f'"{sys.executable}" -m pip install {package}', "for the extras")
    card = first_line("nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader")
    print(f"INFO    graphics card: {card or 'no NVIDIA card found. Grey videos still work, finished pictures will be slow'}")
    print()
    for name, fix, needed in missing:
        print(f"{name} (needed {needed}): {fix}")
    if not missing:
        print("Everything is here. You can start.")


if __name__ == "__main__":
    main()
