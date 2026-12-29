"""Renders a finished Blender scene (Cycles) on rented graphics cards at Modal, or tells you how long your own computer needs.

python cloud.py out/desert/real.blend 1-240 --home        one picture on this computer, then the time for all of them. Free
python cloud.py out/desert/real.blend 1-240               the price, nothing is sent
python cloud.py out/desert/real.blend 120 --yes           one picture in the cloud, a test for a few cents
python cloud.py out/desert/real.blend 1-240 --cards 5 --yes   all of them on 5 cards

Pictures land in out/cloud/<name>/. Finished ones are skipped, so you can stop and go on.
It stops at --max dollars for this run (5). It never starts a run that could bring the month over $25,
so the free $30 of the Modal Starter plan is enough. No option can lift that limit.
Needs `pip install modal` and `python -m modal setup`. The scene file is sent to Modal.
"""
import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

from_here = Path(__file__).resolve().parent
sys.path.insert(0, str(from_here))
try:
    import modal
except ImportError:
    modal = None

OUT = from_here / "out" / "cloud"
JOB = OUT / "job.blend"
SECOND = 0.00104 * 1.25  # dollars for one second of an RTX PRO 6000 with 4 processors and 16 GB. Our real bills were a quarter higher than the plain time
MONTH = 25  # hard limit in dollars for a month, everything in the Modal account counts
START = 60  # seconds a card needs before its first picture, a guess on the safe side

PACK = """
import bpy, json
s = bpy.context.scene
try:
    bpy.ops.file.pack_all()
except RuntimeError as e:
    print("LOOK:", e)
print("SCENE", json.dumps({"engine": s.render.engine, "camera": bool(s.camera), "volumes": [v.name for v in bpy.data.volumes if v.filepath]}))
bpy.ops.wm.save_as_mainfile(filepath=JOB, copy=True, compress=True)
"""
RENDER = """
import bpy, time
s = bpy.context.scene
p = bpy.context.preferences.addons["cycles"].preferences
for kind in KINDS:
    try:
        p.compute_device_type = kind
    except TypeError:
        continue
    p.get_devices()
    for d in p.devices:
        d.use = d.type == kind
    if any(d.use for d in p.devices):
        s.cycles.device = "GPU"
        break
else:
    assert not CARD, "no graphics card found, stop before it costs money"
    s.cycles.device = "CPU"
    kind = "CPU"
print("CARD", kind, flush=True)
if hasattr(s.render.image_settings, "media_type"):
    s.render.image_settings.media_type = "IMAGE"
s.render.image_settings.file_format = "PNG"
s.render.use_file_extension = True
s.render.use_persistent_data = True
for n in FRAMES:
    t = time.time()
    s.frame_set(n)
    s.render.filepath = f"{FOLDER}/{n:05d}.png"
    bpy.ops.render.render(write_still=True)
    print("PICTURE", n, round(time.time() - t, 2), flush=True)
"""
# Modal has no OptiX files, and without them Blender would quietly use the slow processor. They come from the same NVIDIA driver.
OPTIX = r"""[ -e /usr/share/nvidia/nvoptix.bin ] && exit 0
V=$(nvidia-smi --query-gpu=driver_version --format=csv,noheader | head -1); cd /tmp
for h in tesla XFree86/Linux-x86_64; do curl -fsSL -o d.run https://us.download.nvidia.com/$h/$V/NVIDIA-Linux-x86_64-$V.run && break; done
sh d.run -x --target /tmp/drv >/dev/null 2>&1; cd /tmp/drv; L=/usr/lib/x86_64-linux-gnu
for l in libnvoptix libnvidia-rtcore libnvidia-gpucomp libnvidia-ptxjitcompiler; do [ -e $L/$l.so.$V ] || cp $l.so.$V $L/; done
ln -sf libnvoptix.so.$V $L/libnvoptix.so.1; ldconfig; mkdir -p /usr/share/nvidia; cp nvoptix.bin /usr/share/nvidia/"""


def numbers(text):
    """'1-4,9' -> [1, 2, 3, 4, 9]"""
    out = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        out += range(int(a), int(b or a) + 1)
    return sorted(set(out))


def price(pictures, seconds, cards):
    """(dollars, minutes) for the whole run."""
    cards = min(cards, pictures)
    work = pictures * seconds
    return (work + cards * START) * SECOND, (math.ceil(pictures / cards) * seconds + START) / 60


def render(frames):
    """Runs in the cloud."""
    folder = Path("/tmp/pictures")
    folder.mkdir(exist_ok=True)
    for old in folder.glob("*.png"):
        old.unlink()
    start = time.time()
    subprocess.run(["bash", "-c", OPTIX])
    code = f"KINDS, CARD, FRAMES, FOLDER = ('OPTIX', 'CUDA'), True, {frames!r}, {str(folder)!r}\n" + RENDER
    r = subprocess.run(["/b/blender", "-b", "/job.blend", "--python-exit-code", "3", "--python-expr", code], capture_output=True, text=True)
    pics = {p.name: p.read_bytes() for p in folder.glob("*.png")}
    return pics, time.time() - start, "" if len(pics) == len(frames) else (r.stdout + r.stderr)[-2500:]


if modal:
    image = (modal.Image.debian_slim(python_version="3.12")
             .apt_install("curl", "xz-utils", "libx11-6", "libxxf86vm1", "libxfixes3", "libxi6", "libxkbcommon0", "libxrender1", "libsm6", "libice6", "libgl1", "libegl1", "libgomp1")
             .run_commands("mkdir /b && curl -fsSL https://download.blender.org/release/Blender5.3/blender-5.3.1-linux-x64.tar.xz | tar xJ -C /b --strip-components=1")
             .env({"NVIDIA_DRIVER_CAPABILITIES": "all"}))
    if modal.is_local():
        image = image.add_local_file(JOB, "/job.blend")
    app = modal.App("blockout-to-film")
    render = app.function(image=image, gpu="RTX-PRO-6000", cpu=4, memory=16384, timeout=1800, retries=0, scaledown_window=5)(render)


def spent():
    """Dollars used this month, from Modal itself."""
    r = subprocess.run([sys.executable, "-X", "utf8", "-m", "modal", "billing", "report", "--for", "this month", "--json"], capture_output=True, text=True, encoding="utf8")
    if r.returncode or "[" not in r.stdout:
        sys.exit("Modal does not answer. Log in first: python -m modal setup\n" + r.stderr[-500:])
    return sum(float(x["cost"]) for x in json.loads(r.stdout[r.stdout.index("["):]))


def blender(*args):
    from doctor import find_blender
    program = find_blender() or sys.exit("Blender is missing. Run python doctor.py")
    r = subprocess.run([program, "-b", *args], capture_output=True, text=True, encoding="utf8", errors="replace")
    if r.returncode:
        sys.exit((r.stdout + r.stderr)[-2500:])
    return r.stdout


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("scene", type=Path)
    p.add_argument("frames", type=numbers)
    p.add_argument("--home", action="store_true")
    p.add_argument("--cards", type=int, default=1)
    p.add_argument("--max", type=float, default=5)
    p.add_argument("--yes", action="store_true")
    a = p.parse_args()
    a.cards = max(1, min(a.cards, 10))
    out = OUT / a.scene.stem if a.scene.stem != "real" else OUT / a.scene.resolve().parent.name
    out.mkdir(parents=True, exist_ok=True)
    if a.home:
        frame = a.frames[len(a.frames) // 2]
        (out / "home").mkdir(exist_ok=True)
        code = f"KINDS, CARD, FRAMES, FOLDER = ('OPTIX', 'HIP', 'METAL', 'ONEAPI', 'CUDA'), False, [{frame}], {(out / 'home').as_posix()!r}\n" + RENDER
        log = blender(str(a.scene), "--python-exit-code", "3", "--python-expr", code)
        sec = float(next(x for x in log.splitlines() if x.startswith("PICTURE")).split()[2])
        card = next(x for x in log.splitlines() if x.startswith("CARD")).split()[1]
        print(f"This computer ({card}): {sec:.0f} s for one picture, about {sec * len(a.frames) / 3600:.1f} hours for {len(a.frames)}. Look at {out / 'home' / f'{frame:05d}.png'}")
        return
    todo = [n for n in a.frames if not (out / f"{n:05d}.png").exists()]
    if not todo:
        return print("All pictures are finished:", out)
    speed = out / "speed.json"
    sec = json.loads(speed.read_text())["seconds"] if speed.exists() else None
    dollars, minutes = price(len(todo), sec or 30, a.cards)
    print(f"{len(todo)} pictures on {min(a.cards, len(todo))} card(s): about ${dollars:.2f} and {minutes:.0f} minutes" + ("" if sec else ". This is a guess with 30 s for a picture, test one picture first"))
    if dollars > a.max:
        sys.exit(f"STOP: this is more than --max ${a.max:g}")
    if not a.yes:
        return print("Nothing was sent. Add --yes to pay for it.")
    if not modal:
        sys.exit("Modal is missing: pip install modal, then python -m modal setup")
    used = spent()
    print(f"used this month: ${used:.2f}")
    if used + dollars > MONTH:
        sys.exit(f"STOP: this month would go over ${MONTH}")
    log = blender(str(a.scene), "--python-exit-code", "3", "--python-expr", f"JOB = {JOB.as_posix()!r}\n" + PACK)
    info = json.loads(next(x for x in log.splitlines() if x.startswith("SCENE")).split(" ", 1)[1])
    if info["engine"] != "CYCLES" or not info["camera"]:
        sys.exit(f"STOP: the scene needs Cycles and a camera, it has {info}. A grey scene is quick at home.")
    if info["volumes"]:
        sys.exit(f"STOP: smoke from files does not travel with the scene: {info['volumes']}")
    size = max(1, min(12, math.ceil(len(todo) / a.cards)))
    parts = [todo[i:i + size] for i in range(0, len(todo), size)]
    done, busy = 0, 0.0
    with app.run():
        for pics, took, trouble in render.with_options(max_containers=a.cards).map(parts, order_outputs=False):
            for name, data in pics.items():
                (out / name).write_bytes(data)
            done, busy = done + len(pics), busy + took
            print(f"{done}/{len(todo)}, about ${busy * SECOND:.2f}", trouble, flush=True)
            if trouble or busy * SECOND > min(a.max, MONTH - used):
                print("STOP:", "a picture failed" if trouble else "the limit for this run")
                break
    if done:
        speed.write_text(json.dumps({"seconds": round(busy / done, 1)}))
    print("DONE:" if done == len(todo) else "NOT FINISHED:", out)


if __name__ == "__main__":
    main()
