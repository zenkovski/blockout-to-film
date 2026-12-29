"""A film of how a scene was built: the parts fly in, the camera appears and flies its path, then you see its shot.

blender -b --factory-startup --python buildup.py -- scenes/desert.json     needs out/desert/scene.blend from blockout.py
blender -b --factory-startup --python buildup.py -- car.glb                any 3D model: the parts fly together
Add --tall for 1080x1920, only for a model. Add --hide shadow,floor to leave out parts with these words in the name.

The film is out/<name>/buildup.mp4. Needs ffmpeg. No light and no real materials, so it takes well under a second per picture.
"""
import json
import math
import random
import shutil
import subprocess
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from blockout import CANDY, aim, paint, tube  # noqa: E402


def soft(t):
    t = max(0, min(1, t))
    return 1 - (1 - t) ** 3


def slow(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def corners(o):
    return [o.matrix_world @ Vector(c) for c in o.bound_box]


def loose():
    """Parts that can fly alone: every mesh that does not hang on another mesh."""
    def alone(o):
        p = o.parent
        while p:
            if p.type == "MESH":
                return False
            p = p.parent
        return True
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and not o.hide_render and alone(o)]


def flights(parts, ways, starts, long):
    """delta_location adds to the place of a part, so moves that are already in the scene stay as they are."""
    plan = []
    for o, way, start in zip(parts, ways, starts):
        turn = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted_safe().to_3x3() if o.parent else None
        plan.append((o, turn @ way if turn else way, start, o.delta_location.copy()))

    def at(n):
        for o, way, start, home in plan:
            o.delta_location = home + way * (1 - soft((n - start) / long))
    return at


def look(size, fps):
    s = bpy.context.scene
    s.render.engine = "BLENDER_WORKBENCH"
    (s.render.resolution_x, s.render.resolution_y), s.render.fps = size, fps
    s.render.resolution_percentage = 100
    shade = s.display.shading
    shade.light, shade.show_cavity, shade.show_shadows = "STUDIO", True, False  # shadows of a big model cost minutes
    shade.cavity_type = "BOTH"
    s.view_settings.view_transform = "Standard"
    s.world = s.world or bpy.data.worlds.new("world")
    s.world.color = (0.05, 0.05, 0.055)
    if hasattr(s.render.image_settings, "media_type"):
        s.render.image_settings.media_type = "IMAGE"  # blockout.py leaves it on video
    s.render.image_settings.file_format = "PNG"
    s.render.use_file_extension = True
    return s, shade


def shoot(s, folder, count):
    s.render.filepath = str(folder / f"{count:05d}.png")
    bpy.ops.render.render(write_still=True)
    return count + 1


def film(folder, fps, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", str(folder / "%05d.png"), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    shutil.rmtree(folder)


def scene_film(file, out, pics):
    plan = json.loads(file.read_text(encoding="utf8"))
    blend = out / "scene.blend"
    if not blend.exists():
        sys.exit(f"{blend} is missing. Run blockout.py with this scene first.")
    bpy.ops.wm.open_mainfile(filepath=str(blend))
    s = bpy.context.scene
    fps, last, cam = s.render.fps, s.frame_end, s.camera
    s, _ = look((s.render.resolution_x, s.render.resolution_y), fps)
    s.frame_set(1)
    parts = sorted((o for o in loose() if o.name != "floor"), key=lambda o: (o.name.startswith(("hero", "person")), Vector(o.matrix_world.translation).to_2d().length))
    dice = random.Random(4)
    build = round(3.2 * fps)
    long = round(0.8 * fps)
    ways = [Vector((dice.uniform(-1, 1), dice.uniform(-1, 1), 0)) + Vector((0, 0, 7 + o.dimensions.z)) for o in parts]
    fly = flights(parts, ways, [i * (build - long) / max(1, len(parts) - 1) for i in range(len(parts))], long)

    # the camera as you see it from outside: its frame, four rays and its path
    f = [Vector(c) for c in cam.data.view_frame(scene=s)]
    first = cam.data.lens
    rig = [tube("frame", f, "yellow", 0.03, True)] + [tube("ray", [(0, 0, 0), c], "yellow", 0.014) for c in f]
    for o in rig:
        o.parent = cam
    path = []
    for n in range(1, last + 1, 3):
        s.frame_set(n)
        path.append(cam.matrix_world.translation.copy())
    line = tube("path", path, "red", 0.035) if (path[-1] - path[0]).length > 0.05 or len({tuple(round(v, 2) for v in p) for p in path}) > 1 else None
    if line:
        line.data.bevel_factor_mapping_end = "SPLINE"
    mine = rig + ([line] if line else [])
    names = [b["name"] for b in plan["boxes"] if b.get("cut")]
    hidden = [o for o in s.objects if any(o.name == n or o.name.startswith(n + " ") for n in names)]
    v = plan["overview"]
    eye = bpy.data.objects.new("eye", bpy.data.cameras.new("eye"))
    eye.data.lens, eye.data.clip_end = 35, 300
    bpy.context.collection.objects.link(eye)
    target, arm = Vector(v["aim"]), Vector(v["at"]) - Vector(v["aim"])
    draw = round(1.2 * fps)
    fly_by = (last + 1) // 2  # seen from outside the shot runs twice as fast
    total, count = build + draw + fly_by, 0
    for o in hidden:
        o.hide_render = True
    s.camera = eye
    for n in range(total):
        s.frame_set(max(1, min(last, 2 * (n - build - draw) + 1)))
        fly(n)
        for o in mine:
            o.hide_render = n < build
        for o in rig:
            o.scale = (first / cam.data.lens, first / cam.data.lens, 1)
        if line:
            line.data.bevel_factor_end = max(0.001, slow((n - build) / draw))
        a = math.radians(-5 + 10 * n / total)
        aim(eye, target + Vector((arm.x * math.cos(a) - arm.y * math.sin(a), arm.x * math.sin(a) + arm.y * math.cos(a), arm.z)), target)
        count = shoot(s, pics, count)
    for o in hidden:
        o.hide_render = False
    for o in mine:
        o.hide_render = True
    s.camera = cam
    for n in range(1, last + 1):
        s.frame_set(n)
        count = shoot(s, pics, count)
    return fps


def distance(points, middle, back, up, side, tan_x, tan_y):
    """How far the camera must stand so that every point is in the picture."""
    far = 0
    for p in points:
        d = p - middle
        far = max(far, d @ back + max(abs(d @ side) / tan_x, abs(d @ up) / tan_y))
    return far


def model_film(file, pics, tall, hide):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(file))
    fps = 30
    s, shade = look((1080, 1920) if tall else (1280, 720), fps)
    shade.color_type = "OBJECT"
    for o in s.objects:
        if hide and o.type == "MESH" and any(h in " ".join([o.name, *(m.name for m in o.data.materials if m)]).lower() for h in hide):
            o.hide_render = True
    for o in s.objects:
        o.animation_data_clear()
    bpy.context.view_layer.update()
    parts = sorted(loose(), key=lambda o: o.name)
    seen = [o for o in s.objects if o.type == "MESH" and not o.hide_render]
    if not parts:
        sys.exit("There is no mesh in this file.")
    if len(parts) < 4:
        print(f"LOOK: this model has only {len(parts)} part(s). In Blender: Edit Mode, P, By Loose Parts, then export it again.")
    for i, o in enumerate(seen):
        o.color = (*CANDY[(i * 5 + i // 6) % 6], 1)
    home = [p for o in seen for p in corners(o)]
    lo, hi = (Vector([f(p[k] for p in home) for k in range(3)]) for f in (min, max))
    middle, big = (lo + hi) / 2, (hi - lo).length / 2
    dice, ways, away = random.Random(4), [], []
    for o in parts:
        own = corners(o)
        d = sum(own, Vector()) / 8 - middle
        d = d.normalized() if d.length > big * 0.02 else Vector((0, 0, 1))
        ways.append(d * big * dice.uniform(0.35, 0.95) + Vector((0, 0, big * (0.1 + 0.4 * max(0, d.z)))))
        ways[-1].z = max(ways[-1].z, lo.z - min(p.z for p in own))  # nothing goes under the floor
        away += [p + ways[-1] for p in own]
    build, stay = round(3.5 * fps), round(2.5 * fps)
    fly = flights(parts, ways, [dice.uniform(0, 0.9 * fps) for _ in parts], build - fps)
    step = big / 3
    for i in range(-15, 16):
        for a, b in (((-15, i), (15, i)), ((i, -15), (i, 15))):
            paint(tube("grid", [(middle.x + x * step, middle.y + y * step, lo.z) for x, y in (a, b)], "coal", big * 0.0018), "dark")
    eye = bpy.data.objects.new("eye", bpy.data.cameras.new("eye"))
    eye.data.lens, eye.data.clip_start, eye.data.clip_end = 45, big / 100, big * 100
    bpy.context.collection.objects.link(eye)
    s.camera = eye
    frame = eye.data.view_frame(scene=s)
    tan_x, tan_y = max(abs(c.x / c.z) for c in frame), max(abs(c.y / c.z) for c in frame)

    def view(n):
        a, high = math.radians(-60 + 80 * n / (build + stay)), math.radians(20)
        back = Vector((math.cos(a) * math.cos(high), math.sin(a) * math.cos(high), math.sin(high)))
        side = Vector((0, 0, 1)).cross(back).normalized()
        return back, back.cross(side), side
    far = [1.08 * max(distance(points, middle, *view(n), tan_x, tan_y) for n in range(0, build + stay, 5)) for points in (away, home)]
    for n in range(build + stay):
        fly(n)
        aim(eye, middle + view(n)[0] * (far[0] + (far[1] - far[0]) * slow(n / build)), middle)
        shoot(s, pics, n)
    print(f"{len(parts)} parts")
    return fps


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    file = Path(args[0]).resolve()
    hide = args[args.index("--hide") + 1].lower().split(",") if "--hide" in args else []
    out = ROOT / "out" / file.stem
    pics = out / "buildup-pictures"
    shutil.rmtree(pics, ignore_errors=True)
    pics.mkdir(parents=True)
    fps = scene_film(file, out, pics) if file.suffix == ".json" else model_film(file, pics, "--tall" in args, hide)
    film(pics, fps, out / "buildup.mp4")
    print("DONE:", out / "buildup.mp4")


if __name__ == "__main__":
    main()
