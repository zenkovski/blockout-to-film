"""Finds the beat of a song and turns "this shot is 4 beats long" into exact seconds.

python beats.py song.mp3                                  tempo and the seconds of the strong hits
python beats.py song.mp3 --start 11.8 --shots 4 4 2 2 1 1   where to cut, on whole frames
Add --fps 60 for another frame rate (24 is the default) and --bpm 131 if you know the tempo.

Needs ffmpeg and numpy. Only for songs with one steady tempo. Listen to the first cut yourself.
"""
import argparse
import subprocess

import numpy as np

RATE, HOP = 22050, 220
HZ = RATE / HOP


def hits(x):
    """How strongly a low drum starts, about 100 times a second."""
    n = 1024
    x = np.concatenate([np.zeros(n // 2, np.float32), x, np.zeros(n, np.float32)])  # so row i is centred on its own time
    rows = np.lib.stride_tricks.sliding_window_view(x, n)[::HOP] * np.hanning(n)
    low = np.log1p(np.abs(np.fft.rfft(rows)[:, 1:8]).sum(1))  # about 20 to 150 Hz
    up = np.maximum(0, low - np.concatenate([np.full(3, low[0]), low[:-3]]))
    return up / max(np.percentile(up, 99.5), 1e-6)


def tempo(up, bpm=None):
    """(beats per minute, second of the first beat). Tries every tempo and offset and keeps the one that lands on most hits."""
    def score(b):
        step = HZ * 60 / b
        shifts = np.arange(0, step, 1.0)
        spots = (shifts[:, None] + np.arange(int((len(up) - step) / step)) * step).round().astype(int)
        s = up[spots].mean(1)
        return s.max(), shifts[s.argmax()] / HZ
    if bpm is None:
        rough = max(np.arange(80, 180, 0.25), key=lambda b: score(b)[0])
        bpm = max(np.arange(rough - 0.5, rough + 0.5, 0.02), key=lambda b: score(b)[0])
    return float(bpm), float(score(bpm)[1])


def cuts(beats, bpm, start, fps):
    """First frame of every shot and the end. Rounded from the whole sum, so errors do not add up."""
    marks = start + np.concatenate([[0], np.cumsum(beats)]) * 60 / bpm
    return [round(float(m) * fps) for m in marks]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("song")
    p.add_argument("--start", type=float, help="second where the first shot starts, moved to the closest beat")
    p.add_argument("--shots", type=float, nargs="+", help="length of every shot in beats")
    p.add_argument("--fps", type=float, default=24)
    p.add_argument("--bpm", type=float)
    a = p.parse_args()
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.song, "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    up = hits(np.frombuffer(raw, np.float32))
    bpm, first = tempo(up, a.bpm)
    print(f"{bpm:.2f} beats per minute, first beat at {first:.3f} s, one beat = {60 / bpm * a.fps:.2f} frames")
    if not a.shots:
        top = [i for i in range(1, len(up) - 1) if up[i] > 0.6 and up[i] == up[max(0, i - 12):i + 13].max()]
        print("strong hits: " + ", ".join(f"{i / HZ:.2f}" for i in top[:60]) + (" ..." if len(top) > 60 else ""))
        return
    start = first if a.start is None else first + round((a.start - first) * bpm / 60) * 60 / bpm
    marks = cuts(a.shots, bpm, start, a.fps)
    for i, (x, y) in enumerate(zip(marks, marks[1:]), 1):
        print(f"shot {i}: {x / a.fps:8.3f} to {y / a.fps:8.3f} s   {y - x} frames")


if __name__ == "__main__":
    main()
