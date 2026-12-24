"""Cuts several shots into one video that jumps or slides between the grey and the finished look.

python montage.py edits/reel.json out/reel.mp4

`look` is a list of [second in the shot, 0 = grey .. 1 = finished]. Two points at the same second make a hard cut.
`y` says which part stays when a shot is too tall: 0 = top, 1 = bottom.
`music` is a sound file for the whole film. It sounds far away while the picture is grey. `ambience` is the volume of the shots under it.
Needs ffmpeg with NVENC, numpy and pillow.
"""
import json
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS, RATE = 24, 48000


def look_at(sec, keys):
    now = keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if b > a and a <= sec < b:
            k = (sec - a) / (b - a)
            return p + (q - p) * k * k * (3 - 2 * k)
        if sec >= b:
            now = q
    return now


def reader(file, first, w, h, y, n):
    fit = f"scale={w}:-2:flags=lanczos,crop={w}:'min(ih,{h})':0:'(ih-oh)*{y}',scale={w}:{h}"
    vf = f"select='gte(n,{first})',setpts=N/{FPS}/TB,{fit}"
    return subprocess.Popen(["ffmpeg", "-v", "error", "-i", file, "-vf", vf, "-an", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)


def sound(file, start, n, extra=""):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", file, "-af", f"{extra}apad", "-t", str(n / FPS), "-ac", "2", "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)[: n * RATE // FPS]


def tag(text, w):
    """A small name as (picture, mask)."""
    font = ImageFont.load_default(w // 53)
    box = [round(v) for v in font.getbbox(text, stroke_width=w // 900)]
    im = Image.new("RGBA", (box[2] + w // 200, box[3] + w // 200))
    ImageDraw.Draw(im).text((w // 900, 0), text, font=font, fill="white", stroke_width=w // 900, stroke_fill=(0, 0, 0, 150))
    a = np.array(im)
    return a[..., :3].astype(np.float32), a[..., 3:].astype(np.float32) / 255


def put(pic, name, x, y):
    rgb, m = name
    part = pic[y:y + m.shape[0], x:x + m.shape[1]]
    part[:] = (part * (1 - m) + rgb * m).astype(np.uint8)


def main(edit, out):
    e = json.load(open(edit, encoding="utf8"))
    w, h = e["size"]
    tracks, open_ = [], []
    for s in e["shots"]:
        s["n"], s["first"] = round((s["to"] - s["from"]) * FPS), round(s["from"] * FPS)
        full, dull = (sound(s["film"], s["from"], s["n"], f) for f in ("", "lowpass=f=500,"))  # the grey world sounds far away
        x = np.interp(np.arange(len(full)) / RATE * FPS, np.arange(s["n"]), [look_at((s["first"] + i) / FPS, s["look"]) for i in range(s["n"])])[:, None]
        t = full * x + dull * (1 - x)
        soft = np.minimum(1, np.minimum(np.arange(len(t)), np.arange(len(t))[::-1]) / (RATE * 0.04))[:, None]
        t = t * min(0.09 / max(np.sqrt((full**2).mean()), 1e-6), 0.8 / max(abs(full).max(), 1e-6))  # all shots about as loud
        tracks.append(t * soft)
        open_.append(x)
    a = np.concatenate(tracks).astype(np.float32)
    if e.get("music"):
        full, dull = (sound(e["music"], 0, len(a) * FPS // RATE, f) for f in ("", "lowpass=f=600,"))
        x = np.concatenate(open_)
        a = (a * e.get("ambience", 0.5) + (full * x + dull * (1 - x)) * 0.8).astype(np.float32)
    end = RATE // (12 if e.get("music") else 2)
    a[-end:] *= np.linspace(1, 0, end, dtype=np.float32)[:, None]
    a.tofile(out + ".f32")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-f", "f32le", "-ar", str(RATE), "-ac", "2", "-i", out + ".f32",
                            "-c:v", "hevc_nvenc", "-preset", "p6", "-rc", "vbr", "-cq", "21", "-b:v", "0", "-maxrate", "90M", "-bufsize", "180M", "-pix_fmt", "yuv420p", "-tag:v", "hvc1", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    total, done, size = sum(s["n"] for s in e["shots"]), 0, w * h * 3
    for s in e["shots"]:
        grey, film = (reader(s[k], s["first"], w, h, s.get("y", 0.5), s["n"]) for k in ("grey", "film"))
        left, right = tag(s["model"], w), tag("Blender", w)
        y = h - h // 14 - left[1].shape[0]
        for i in range(s["n"]):
            g, f = (np.frombuffer(p.stdout.read(size), np.uint8).reshape(h, w, 3).copy() for p in (grey, film))
            x = round(look_at((s["first"] + i) / FPS, s["look"]) * w)
            put(f, left, w // 40, y)
            put(g, right, w - w // 40 - right[1].shape[1], y)
            g[:, :x] = f[:, :x]
            if 0 < x < w:
                g[:, max(0, x - w // 640):x + w // 640] = 255
            left_over = total - done
            if left_over <= FPS // 2:
                g = (g * (left_over / (FPS // 2))).astype(np.uint8)
            enc.stdin.write(g.tobytes())
            done += 1
        for p in (grey, film):
            p.stdout.close()
            p.wait()
    enc.stdin.close()
    if enc.wait():
        sys.exit("ffmpeg failed")
    print(f"OK {out}, {total / FPS:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
