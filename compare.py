"""Grey video and finished video in one picture, with a line that slides between them.

python compare.py out/slider.mp4 out/fuel out/station
python compare.py --beside out/both.mp4 out/fuel/blockout.mp4 out/fuel/film.mp4   both next to each other, any size

Each folder needs blockout.mp4 and film.mp4. Needs ffmpeg, numpy and pillow.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 24
# (second, how much of the finished video you see from the left, 0..1). The shots take turns.
MOVES = [
    [(0, 0), (0.9, 0), (1.8, 1), (2.7, 1), (3.4, 0.5), (4.8, 0.5), (5.5, 1)],
    [(0, 1), (0.8, 1), (1.6, 0), (2.4, 0), (3.1, 0.5), (4.6, 0.5), (5.3, 1)],
]


def line_at(sec, keys):
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if a <= sec < b:
            k = (sec - a) / (b - a)
            return p + (q - p) * k * k * (3 - 2 * k)
    return keys[-1][1]


def frames(file):
    vf = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(file), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def label(frame, text, right, bottom):
    im = Image.fromarray(frame)
    d = ImageDraw.Draw(im)
    font = ImageFont.load_default(24)
    x = W - 32 - d.textlength(text, font=font) if right else 32
    d.text((x, bottom - 48), text, font=font, fill="white", stroke_width=2, stroke_fill="black")
    return np.array(im)


def beside(out, grey, film):
    """Left grey, right finished, as tall and as fast as the finished one. Sound from the finished one."""
    size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=height,avg_frame_rate", "-of", "csv=p=0", film], capture_output=True, text=True, check=True).stdout.strip()
    h, fps = size.split(",")[:2]
    fit = f"fps={fps},scale=-2:{int(h) // 2 * 2}:flags=lanczos,setsar=1,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", grey, "-i", film, "-filter_complex", f"[0:v]{fit}[a];[1:v]{fit}[b];[a][b]hstack=shortest=1[v]", "-map", "[v]", "-map", "1:a?", "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)


def main(out, folders):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    clips = [(frames(Path(f) / "blockout.mp4"), frames(Path(f) / "film.mp4")) for f in folders]
    sizes = [min(len(g), len(r)) for g, r in clips]
    for f in folders:
        cmd += ["-i", str(Path(f) / "film.mp4")]
    sound = "".join(f"[{i + 1}:a]apad,atrim=0:{n / FPS},asetpts=PTS-STARTPTS[a{i}];" for i, n in enumerate(sizes))
    sound += "".join(f"[a{i}]" for i in range(len(sizes))) + f"concat=n={len(sizes)}:v=0:a=1[a]"
    cmd += ["-filter_complex", sound, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)]
    pipe = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for c, ((grey, real), n) in enumerate(zip(clips, sizes)):
        rows = np.where(real[n // 2].max(axis=(1, 2)) > 24)[0]
        top, bottom = rows[0], rows[-1] + 1  # wide shots have black bars, keep the line out of them
        for i in range(n):
            x = round(line_at(i / FPS, MOVES[c % len(MOVES)]) * W)
            pic = label(grey[i], "Blender", True, bottom)
            pic[:, :x] = label(real[i], "Seedance", False, bottom)[:, :x]
            if 0 < x < W:
                pic[top:bottom, max(0, x - 2):x + 2] = 255
            pipe.stdin.write(pic.tobytes())
    pipe.stdin.close()
    if pipe.wait():
        sys.exit("ffmpeg failed")


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "--beside":
        beside(*sys.argv[2:])
    elif len(sys.argv) > 2 and not sys.argv[1].startswith("-"):
        main(sys.argv[1], sys.argv[2:])
    else:
        sys.exit(__doc__)
