"""Camera moves: one street, one hero, one camera setting per move.

python moves.py            checks all moves and writes docs/camera-moves.md
python moves.py --render   also films every move in Blender (free) and makes the pictures in docs/moves
python moves.py --render "dolly in"   films only this one again
"""
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from scene import load, problems

ROOT = Path(__file__).resolve().parent
OUT, DOCS = ROOT / "out", ROOT / "docs"
W, H, COLS, STEP = 320, 180, 3, 2  # one small picture, pictures in a row, every 2nd frame


def slug(name):
    return name.replace(",", "").replace("'", "").replace(" ", "-")


def scenes(data):
    """Every move as a full scene: the shared street plus what the move changes."""
    for group in data["groups"]:
        for m in group["moves"]:
            s = json.loads(json.dumps(data["street"]))
            s["people"][0].update(m.get("hero", {}))
            s["people"] += m.get("people", [])
            s["boxes"] += m.get("boxes", [])
            s["camera"] = m["camera"]
            yield m["name"], s


def page(data):
    n = sum(len(g["moves"]) for g in data["groups"])
    out = ["# Camera moves", "", f"{n} moves you can build, and {len(data['words'])} tricks for the prompt or the edit. Every small film below is our own grey Blender render.", "",
           "**How to use it:** copy the `camera` line into your scene. Then change the numbers to fit your place. `at` is where the camera is, `aim` is what it looks at, in metres. In these examples the hero stands at `[0, 0]` and looks at the camera from there.", "",
           "Write the English name of the move into the `action` text of your scene too. The video model then gets it as a picture and as words.", "",
           "**Risk** says how often a video model gets the move wrong. It is our estimate: we paid for only a few of these moves. The seconds are a good length for one shot.", "",
           "You do not know the name of what you want? Go to [pick-a-shot.md](pick-a-shot.md).", "",
           "This page is made by `python moves.py` from [`moves.json`](../moves.json).", ""]
    for g in data["groups"]:
        out += [f"## {g['name']}", "", f"![{g['name']}](moves/{slug(g['name'].lower())}.webp)", ""]
        for m in g["moves"]:
            out += [f"**{m['name'].capitalize()}.** {m['use']}", "```json", f'"camera": {json.dumps(m["camera"])}', "```"]
            extra = {k: m[k] for k in ("hero", "people", "boxes") if k in m}
            if extra:
                out += ["Also in the scene: `" + json.dumps(extra)[1:-1] + "`"]
            low, high = m["seconds"]
            out += ["", f"Risk: {m['risk']}. Length: {low} to {high} s." + (f" {m['note']}" if "note" in m else ""), ""]
    out += ["## Looks", "", "Lens, sensor and light for a feeling. Put the `camera` part into the camera of your scene and the light into `light` in `story`.", ""]
    for x in data["looks"]:
        out += [f"**{x['name'].capitalize()}.** {x['use']}", "```json", json.dumps(x["camera"])[1:-1], "```", f"Light: {x['light']}", ""]
    for how, title, text in (("prompt", "Only as words", "Grey boxes do not help much with these. Write them into the prompt."), ("edit", "Made in the edit", "Do not pay a video model for these. Film clean shots and do it after.")):
        out += [f"## {title}", "", text, ""] + [f"- **{w['name'].capitalize()}.** {w['use']}" for w in data["words"] if w["how"] == how] + [""]
    out.pop()
    return "\n".join(out) + "\n"


def render(name, scene):
    file = OUT / "moves" / f"move-{slug(name)}.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(scene), encoding="utf8")
    r = subprocess.run([os.environ.get("BLENDER", "blender"), "-b", "--factory-startup", "--python", str(ROOT / "blockout.py"), "--", str(file)], capture_output=True, text=True, errors="replace")
    if "DONE:" not in r.stdout:
        sys.exit(f"{name}: {r.stdout[-800:]}{r.stderr[-800:]}")


def sheet(group):
    """All moves of a group next to each other in one looping picture."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    films = []
    for m in group["moves"]:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT / f"move-{slug(m['name'])}" / "blockout.mp4"), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        films.append(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)[::STEP])
    rows, font, pics = -(-len(films) // COLS), ImageFont.load_default(17), []
    for i in range(len(films[0])):
        im = Image.new("RGB", (COLS * W, rows * H), (20, 20, 20))
        d = ImageDraw.Draw(im)
        for k, (f, m) in enumerate(zip(films, group["moves"])):
            x, y = k % COLS * W, k // COLS * H
            im.paste(Image.fromarray(f[i]), (x, y))
            d.text((x + 9, y + H - 28), m["name"], font=font, fill="white", stroke_width=2, stroke_fill="black")
        pics.append(im)
    (DOCS / "moves").mkdir(exist_ok=True)
    pics[0].save(DOCS / "moves" / f"{slug(group['name'].lower())}.webp", save_all=True, append_images=pics[1:], duration=round(1000 * STEP / 24), loop=0, quality=60, method=4)


def main():
    data = load(ROOT / "moves.json")
    every, bad = list(scenes(data)), 0
    for name, s in every:
        for p in problems(s):
            print(f"PROBLEM: {name}: {p}")
            bad += 1
    if bad:
        sys.exit(1)
    (DOCS / "camera-moves.md").write_text(page(data), encoding="utf8", newline="\n")
    if "--render" in sys.argv:
        if not shutil.which(os.environ.get("BLENDER", "blender")):
            sys.exit("Blender not found. Put its full path into the environment variable BLENDER.")
        only = sys.argv[sys.argv.index("--render") + 1:]
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(lambda e: render(*e), [e for e in every if not only or e[0] in only]))
        for g in data["groups"]:
            sheet(g)
    print(f"OK {len(every)} moves")


if __name__ == "__main__":
    main()
