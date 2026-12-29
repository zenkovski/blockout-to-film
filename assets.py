"""Finds and downloads free models, ground textures and skies from Poly Haven. All of them are CC0: free, also for paid work.

python assets.py find tree                names that fit, with the kind
python assets.py find "forest path" ground     only model, ground or sky
python assets.py get boulder_01           into assets/boulder_01/, 2k pictures. Add 1k or 4k for another size

Every file is checked against the size and checksum from Poly Haven. assets/CREDITS.md keeps the list.
"""
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "assets"
API, FILES = "https://api.polyhaven.com", "https://dl.polyhaven.org/"
KINDS = {0: "sky", 1: "ground", 2: "model"}
LIMIT = 300  # MB
GOOD = {".gltf", ".bin", ".jpg", ".png", ".hdr", ".exr"}


def web(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "blockout-to-film/1.0"}), timeout=120).read()


def score(words, name, about):
    """How many words fit. A word in the name counts more than one in the tags."""
    title = name.lower().replace("-", "_").split("_")
    tags = " ".join([*about.get("tags", []), *about.get("categories", [])]).lower().split()
    return sum(3 * any(t.startswith(w) for t in title) + any(t.startswith(w) for t in tags) for w in words)


def files(kind, name, tree, size):
    """[(facts, path)] for the download."""
    if kind == "sky":
        return [(tree["hdri"][size]["hdr"], f"{name}.hdr")]
    if kind == "ground":
        return [(tree[k][size]["jpg"], f"{k}.jpg") for k in ("Diffuse", "Rough", "nor_gl", "Displacement") if k in tree]
    main = tree["gltf"][size]["gltf"]
    return [(main, f"{name}.gltf"), *((v, k) for k, v in main.get("include", {}).items())]


def save(folder, facts, path):
    goal = (folder / path).resolve()
    if not goal.is_relative_to(folder.resolve()) or goal.suffix.lower() not in GOOD or not facts["url"].startswith(FILES):
        raise ValueError(f"strange file, not downloaded: {path}")
    data = web(facts["url"])
    if len(data) != facts["size"] or hashlib.md5(data).hexdigest() != facts["md5"]:
        raise ValueError(f"damaged download: {path}")
    goal.parent.mkdir(parents=True, exist_ok=True)
    goal.write_bytes(data)


def find(text, kind=None):
    words = text.lower().split()
    every = json.loads(web(f"{API}/assets"))
    hits = sorted(((score(words, k, v), k, KINDS.get(v["type"])) for k, v in every.items()), key=lambda h: (-h[0], h[1]))
    hits = [h for h in hits if h[0] and (not kind or h[2] == kind)][:15]
    for _, name, what in hits:
        print(f"{what:7} {name:32} https://polyhaven.com/a/{name}")
    if not hits:
        print("Nothing. Try another English word, or look at the other places in docs/build-a-scene.md")


def get(name, size="2k"):
    code = urllib.parse.quote(name, safe="")
    about, tree = (json.loads(web(f"{API}/{what}/{code}")) for what in ("info", "files"))
    kind, folder = KINDS[about["type"]], ROOT / code
    todo = files(kind, code, tree, size)
    mb = sum(f["size"] for f, _ in todo) / 1e6
    if mb > LIMIT:
        sys.exit(f"STOP: {mb:.0f} MB. Try a smaller size, for example 1k")
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(lambda x: save(folder, *x), todo))
    book = ROOT / "CREDITS.md"
    old = book.read_text(encoding="utf8") if book.exists() else "# Where things come from\n\n"
    line = f"- {code} ({kind}): {', '.join(about.get('authors', {}))}, Poly Haven, CC0, https://polyhaven.com/a/{code}\n"
    if line not in old:
        book.write_text(old + line, encoding="utf8")
    print(f"OK: {kind} {code}, {mb:.0f} MB, in {folder}")


if __name__ == "__main__":
    if len(sys.argv) in (3, 4) and sys.argv[1] in ("find", "get"):
        {"find": find, "get": get}[sys.argv[1]](*sys.argv[2:])
    else:
        sys.exit(__doc__)
