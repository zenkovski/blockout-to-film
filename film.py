"""Sends the grey video and the prompt to a video model on Segmind and saves the finished shot.

python film.py scenes/desert.json                       shows the price and stops
python film.py scenes/desert.json --yes                 pays and films
python film.py scenes/desert.json --model seedance --picture hero.png --yes

The key comes from the environment: SEGMIND_API_KEY. Never write it into a file of this repo.
"""
import argparse
import base64
import json
import mimetypes
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from prompt import prompt
from scene import load, warnings

API = "https://api.segmind.com"
RATIOS = {"16:9": 16 / 9, "9:16": 9 / 16, "1:1": 1, "4:3": 4 / 3, "3:4": 3 / 4, "21:9": 21 / 9}
LINES = {"480p": 480, "720p": 720, "1080p": 1080}


def price(model, res, seconds):
    """Dollars for one try, December 2026. The seconds of the grey video are billed too."""
    if model == "happywan":
        return {"480p": 0.042105, "720p": 0.08421, "1080p": 0.16842}[res] * seconds * 2
    rate = 7.36841 if res == "1080p" else 6.736832  # per million video tokens
    return LINES[res] ** 2 * 16 / 9 * 24 * seconds * 2 / 1024 / 1e6 * rate


def ratio(scene):
    w, h = scene.get("size", [1280, 720])
    return min(RATIOS, key=lambda r: abs(RATIOS[r] - w / h))


def request(model, scene, res, video, pictures=()):
    """What we send. The two models use other names for the same things."""
    pictures = list(pictures)
    text = prompt(scene, picture=bool(pictures))
    at = "@" if model == "seedance" else ""
    text = re.sub(r"@(video|image)(\d+)", lambda m: f"{at}{m[1].title()} {m[2]}", text)
    body = {"prompt": text, "reference_videos": [video], "duration": scene["seconds"]}
    if pictures:
        body["reference_images"] = pictures
    if model == "seedance":
        return "seedance-2.5", body | {"resolution": res, "aspect_ratio": ratio(scene), "generate_audio": True, "output_codec": "h264"}
    return "happywan", body | {"resolution": res.upper(), "ratio": ratio(scene), "audio": True, "reference_task_type": "reference"}


def call(url, key, body=None):
    # Without a user agent of its own, urllib is often refused.
    head = {"x-api-key": key, "Content-Type": "application/json", "User-Agent": "blockout-to-film"}
    req = urllib.request.Request(url, json.dumps(body).encode() if body else None, head)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Segmind says {e.code}: {e.read().decode(errors='replace')[:400]}")


def upload(file, key):
    kind = mimetypes.guess_type(file)[0]
    data = f"data:{kind};base64,{base64.b64encode(Path(file).read_bytes()).decode()}"
    return call("https://workflows-api.segmind.com/upload-asset", key, {"data_urls": [data]})["file_urls"][0]


def links(x):
    if isinstance(x, str):
        return [x] if x.startswith("http") else []
    return [u for v in (x.values() if isinstance(x, dict) else x if isinstance(x, list) else []) for u in links(v)]


def advice(scene):
    """What the library knows about the `move` of this scene."""
    data = load(Path(__file__).resolve().parent / "moves.json")
    m = next((m for g in data["groups"] for m in g["moves"] if m["name"] == scene.get("move")), None)
    if not m:
        return []
    low, high = m["seconds"]
    out = [f"{m['name']}: risk {m['risk']}, best {low} to {high} s"] + ([m["note"]] if "note" in m else [])
    return out + ([f"{scene['seconds']} s is longer than this move needs, you pay for every second"] if scene["seconds"] > high else [])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--model", choices=["happywan", "seedance"], default="happywan")
    ap.add_argument("--res", choices=list(LINES), default="480p")
    ap.add_argument("--picture", help="a clear picture of the hero")
    ap.add_argument("--yes", action="store_true", help="pay and film")
    a = ap.parse_args()
    scene, out = load(a.scene), Path("out") / Path(a.scene).stem
    print(f"{a.model}, {a.res}, {scene['seconds']} s, {ratio(scene)}: about ${price(a.model, a.res, scene['seconds']):.2f}")
    for line in advice(scene) + warnings(scene):
        print("  " + line)
    if not a.yes:
        return print("Nothing sent. Add --yes to pay and film.")
    key = os.environ.get("SEGMIND_API_KEY") or sys.exit("SEGMIND_API_KEY is missing")
    grey = out / "blockout.mp4"
    if not grey.exists():
        sys.exit(f"{grey} is missing, run blockout.py first")
    files = [Path(a.scene).parent / p["file"] for p in scene["story"].get("pictures", [])] or ([a.picture] if a.picture else [])
    model, body = request(a.model, scene, a.res, upload(grey, key), [upload(f, key) for f in files])
    job = call(f"{API}/v2/{model}", key, body)["request_id"]
    print(f"job {job}")  # paid from here on: keep this id, the result stays for one hour
    start = time.time()
    while (state := call(f"{API}/v2/requests/{job}/status", key)["status"]) not in ("COMPLETED", "FAILED"):
        print(f"  {state} {time.time() - start:.0f} s", flush=True)
        time.sleep(20)
    result = call(f"{API}/v2/requests/{job}", key)
    if state == "FAILED":
        sys.exit(f"failed: {str(result)[:400]}")
    found = links(result.get("output", result))
    video = next((u for u in found if ".mp4" in u.lower()), found[0])
    urllib.request.urlretrieve(video, out / "film.mp4")
    print(f"OK {out / 'film.mp4'}")


if __name__ == "__main__":
    main()
