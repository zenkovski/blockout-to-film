"""Reads the camera out of a video: where the cuts are and how the picture moves.

python reference.py clip.mp4                                   a sheet of pictures and the movement in words
python reference.py out/desert/blockout.mp4 out/desert/film.mp4   did the finished film follow the plan?

Needs: pip install opencv-python numpy. Nothing is sent anywhere.
"""
import math
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent
WIDE, HZ = 480, 12  # small pictures, 12 looks in a second


def read(file):
    """Small colour pictures, HZ in a second, and the length in seconds."""
    v = cv2.VideoCapture(str(file))
    fps, out, n = v.get(cv2.CAP_PROP_FPS) or 24, [], 0
    while True:
        ok, im = v.read()
        if not ok:
            break
        if n / fps >= len(out) / HZ:
            out.append(cv2.resize(im, (WIDE, round(WIDE * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA))
        n += 1
    if len(out) < 2:
        sys.exit(f"{file}: cannot read this video")
    return out, n / fps


def step(a, b):
    """Movement of the picture from a to b: right and up in % of the width, zoom in %, roll in degrees, depth.
    Depth = how much near and far things move differently. A pan or a zoom has almost none."""
    a, b = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, b))
    p = cv2.goodFeaturesToTrack(a, 400, 0.005, 8)
    if p is None or len(p) < 12:
        return None
    q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(31, 31), maxLevel=4)
    p, q = p[ok[:, 0] == 1][:, 0], q[ok[:, 0] == 1][:, 0]
    if len(p) < 12:
        return None
    middle = np.float32([a.shape[1] / 2, a.shape[0] / 2])
    m, _ = cv2.estimateAffinePartial2D(p - middle, q - middle, ransacReprojThreshold=2)
    if m is None:
        return None
    rest = np.linalg.norm((p - middle) @ m[:, :2].T + m[:, 2] - (q - middle), axis=1)
    return np.array([-m[0, 2] / WIDE * 100, m[1, 2] / WIDE * 100, (math.hypot(m[0, 0], m[1, 0]) - 1) * 100, -math.degrees(math.atan2(m[1, 0], m[0, 0])), float(np.mean(np.minimum(rest, 20)))])


def lost(a, b):
    """True if almost nothing from picture a can be found again in picture b."""
    a, b = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, b))
    p = cv2.goodFeaturesToTrack(a, 300, 0.005, 8)
    if p is None:
        return True
    look = dict(winSize=(31, 31), maxLevel=4)
    q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, **look)
    back, ok2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, **look)
    return float(np.mean((np.linalg.norm(back - p, axis=2) < 1.5) & (ok == 1) & (ok2 == 1))) < 0.35


def cuts(pics):
    """Numbers of the pictures where a new shot starts. A very fast pan can look like a cut."""
    bars = [cv2.normalize(cv2.calcHist([cv2.cvtColor(x, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [8, 4, 8], [0, 180, 0, 256, 0, 256]), None, 1, 0, cv2.NORM_L1) for x in pics]
    far = [cv2.compareHist(a, b, cv2.HISTCMP_BHATTACHARYYA) for a, b in zip(bars, bars[1:])]
    usual = float(np.median(far))
    out = []
    for i, f in enumerate(far):
        if f > max(0.3, 3 * usual) and i + 1 - (out[-1] if out else -HZ) > HZ // 4 and lost(pics[i], pics[i + 1]):
            out.append(i + 1)
    return out


def movement(pics, start, end):
    """One row for each half second: [second, right, up, zoom, roll, depth], all per second."""
    rows, jump = [], HZ // 2
    for i in range(start, end - 1, jump):
        part = [s for k in range(i, min(i + jump, end - 1)) if (s := step(pics[k], pics[k + 1])) is not None]
        if part:
            rows.append([i / HZ, *(np.mean(part, axis=0) * HZ)])
    return rows


def words(row):
    _, right, up, zoom, roll, _ = row
    out = []
    if abs(right) > 4:
        out.append(("fast " if abs(right) > 80 else "") + ("to the right" if right > 0 else "to the left"))
    if abs(up) > 4:
        out.append("up" if up > 0 else "down")
    if abs(zoom) > 4:
        out.append("closer" if zoom > 0 else "away")
    if abs(roll) > 4:
        out.append("rolls clockwise" if roll > 0 else "rolls counterclockwise")
    return ", ".join(out) or "still"


def travels(rows):
    """Does the camera itself go somewhere? Then near things move more than far ones. A hint, not a proof."""
    much = sum(sum(map(abs, r[1:5])) for r in rows)
    if much < 4 * len(rows):
        return "the camera hardly moves"
    return "the camera itself travels (dolly, truck, crane, drone)" if sum(r[5] for r in rows) / much > 0.6 else "probably only a turn or a zoom from one place"


def sheet(pics, long, file):
    """Up to 16 pictures with their second."""
    pick = np.linspace(0, len(pics) - 1, min(16, len(pics))).round().astype(int)
    tiles = []
    for i in pick:
        im = pics[i].copy()
        for color, thick in (((0, 0, 0), 5), ((255, 255, 255), 2)):
            cv2.putText(im, f"{i / HZ:.1f} s", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, thick, cv2.LINE_AA)
        tiles.append(im)
    tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % 4)
    file.parent.mkdir(parents=True, exist_ok=True)
    cv2.imencode(".jpg", np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]))[1].tofile(str(file))


def compare(plan, film):
    """Share of the planned movement that the film has in the same direction, how strong it is, and where it differs."""
    n = min(len(plan), len(film))
    a, b = (np.array(x)[:n, 1:5] for x in (plan, film))
    moving = np.abs(a).max(axis=1) > 4
    if not moving.any():
        return None
    a, b, t = a[moving], b[moving], np.array(plan)[:n, 0][moving]
    big = np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1)
    same = (a * b).sum(axis=1) / np.maximum(big, 1e-6) > 0.5
    return int(same.sum()), len(same), float(np.linalg.norm(b) / np.linalg.norm(a)), [float(x) for x in t[~same]]


def main():
    if len(sys.argv) == 3:
        (a, la), (b, lb) = read(sys.argv[1]), read(sys.argv[2])
        extra = cuts(b)
        if extra:
            print("CHECK: the film may have a cut at " + ", ".join(f"{c / HZ:.1f} s" for c in extra))
        r = compare(movement(a, 0, len(a)), movement(b, 0, len(b)))
        if r is None:
            return print("The plan has a camera that stands still, there is nothing to compare.")
        good, all_, strong, bad = r
        print(f"plan {la:.1f} s, film {lb:.1f} s: same direction in {good} of {all_} steps, movement {strong:.1f}x as strong")
        if bad:
            print("Look at these seconds yourself: " + ", ".join(f"{t:.1f}" for t in bad))
        return
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    file = Path(sys.argv[1])
    pics, long = read(file)
    out = ROOT / "out" / "references" / f"{file.stem}.jpg"
    sheet(pics, long, out)
    marks = [0, *cuts(pics), len(pics)]
    h, w = pics[0].shape[:2]
    print(f"{long:.1f} s, {w / h:.2f}:1, {len(marks) - 1} shot(s), pictures: {out}")
    for n, (a, b) in enumerate(zip(marks, marks[1:]), 1):
        rows = movement(pics, a, b)
        print(f"Shot {n}: {a / HZ:.1f} to {b / HZ:.1f} s, " + (travels(rows) if rows else "too short or too dark to read"))
        for row in rows:
            print(f"  {row[0]:5.1f} s  {words(row):44} right {row[1]:6.0f}  up {row[2]:6.0f}  zoom {row[3]:6.0f}  roll {row[4]:6.0f}  depth {row[5]:4.0f}")


if __name__ == "__main__":
    main()
