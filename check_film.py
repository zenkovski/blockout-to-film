"""Checks a finished video before you send it: frozen pictures, jerks, flashes, loudness and size.

python check_film.py film.mp4

It reads pictures and sound levels. It cannot tell you if the film is good, so watch it once yourself.
Needs ffmpeg and numpy.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

W, H = 96, 96


def judge(pics):
    """pics = grey pictures (n, h, w) as numbers 0..255. Gives frame numbers for each kind of trouble."""
    p = np.asarray(pics, np.float32)
    d = np.abs(np.diff(p, axis=0)).mean((1, 2))  # d[i] = change from picture i to i + 1
    light = p.mean((1, 2))
    near = np.array([np.median(d[max(0, i - 3):i + 4]) for i in range(len(d))])
    cut = (d > 8) & (d > 4 * near)
    frozen = [i + 1 for i in range(len(d)) if d[i] < 0.02 and near[i] > 0.3]
    flash = [i for i in range(1, len(p) - 1) if min(abs(light[i] - light[i - 1]), abs(light[i] - light[i + 1])) > 25 and abs(light[i + 1] - light[i - 1]) < 10]
    skip = {i + k for i in np.where(cut)[0] for k in (-1, 0, 1)} | {i + k for i in flash for k in (-1, 0)} | {i - 1 for i in frozen}
    jerk = [i + 1 for i in range(len(d)) if i not in skip and near[i] > 0.5 and not 0.5 < d[i] / near[i] < 1.8]
    return {"cuts": [int(i) + 1 for i in np.where(cut)[0] if i + 1 not in flash and i not in flash], "frozen": frozen, "flash": flash, "jerk": jerk}


def pictures(file):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(file), "-vf", f"scale={W}:{H}:flags=area,format=gray", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W)


def loudness(file):
    """Whole loudness in LUFS and the highest peak in dBFS, or None without sound."""
    text = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(file), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf8", errors="replace").stderr
    end = text[text.rfind("Summary:"):]
    a, b = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", end), re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", end)
    return (float(a[1]), float(b[1])) if a and b else None


def main(file):
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,avg_frame_rate", "-of", "json", str(file)], capture_output=True, check=True).stdout)["streams"][0]
    a, b = map(int, info["avg_frame_rate"].split("/"))
    fps, pics = a / b, pictures(file)
    print(f"{info['width']}x{info['height']}, {len(pics)} pictures, {fps:g} fps, {len(pics) / fps:.2f} s, {Path(file).stat().st_size / 1e6:.1f} MB")
    found = judge(pics)
    print(f"cuts: {len(found['cuts'])}")
    for kind, say in (("frozen", "the picture stands still"), ("flash", "one picture is much lighter or darker"), ("jerk", "the speed jumps for one picture")):
        hits = found[kind]
        if hits:
            print(f"LOOK: {say}, {len(hits)}x, at " + ", ".join(f"{i / fps:.2f}" for i in hits[:12]) + " s" + (" ..." if len(hits) > 12 else ""))
    loud = loudness(file)
    if loud is None:
        print("no sound")
    else:
        print(f"sound: {loud[0]:.1f} LUFS, peak {loud[1]:.1f} dBFS")
        if loud[1] > -1:
            print("LOOK: the sound is close to clipping, keep the peak under -1 dBFS")
    if not any(found[k] for k in ("frozen", "flash", "jerk")):
        print("OK: no frozen pictures, flashes or jerks")


if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
