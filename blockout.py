"""Builds the grey scene in Blender, checks it and renders it.

blender -b --factory-startup --python blockout.py -- scenes/market.json

Add --candy for a second video in pastel colours. It is for showing, the video model gets the grey one.
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import body  # noqa: E402
import shapes  # noqa: E402
from scene import PERSON_H, PERSON_R, SIT_H, arms_at, focus_at, frames, lamp_on, lens_at, load, problems, roll_at, sensor_of, solids, turn_at, warnings  # noqa: E402

COLORS = {"grey": (0.6, 0.6, 0.6), "dark": (0.2, 0.2, 0.2), "light": (0.92, 0.92, 0.92), "yellow": (1.0, 0.68, 0.02), "blue": (0.05, 0.16, 0.6), "red": (0.72, 0.06, 0.05), "orange": (1.0, 0.32, 0.03), "lamp": (1, 1, 1), "off": (0.1, 0.1, 0.1), "floor": (0.38, 0.38, 0.38), "face": (0.97, 0.94, 0.88), "black": (0.012, 0.012, 0.012), "coal": (0.045, 0.045, 0.05), "brick": (0.42, 0.12, 0.06), "sand": (0.5, 0.42, 0.28), "navy": (0.012, 0.02, 0.05), "green": (0.12, 0.85, 0.05), "gold": (0.7, 0.42, 0.08)}
CANDY = [(0.80, 0.38, 0.55), (0.36, 0.72, 0.56), (0.50, 0.45, 0.88), (0.90, 0.66, 0.34), (0.32, 0.62, 0.80), (0.84, 0.46, 0.38)]


def paint(obj, color):
    obj.color = (*COLORS[color], 1)
    return obj


def box(name, lo, hi, color):
    bpy.ops.mesh.primitive_cube_add(size=1, location=[(a + b) / 2 for a, b in zip(lo, hi)])
    o = bpy.context.object
    o.name, o.scale = name, [b - a for a, b in zip(lo, hi)]
    return paint(o, color)


def figure(name, p, color):
    """A person with a head and two arms. Use it for people close to the lens or people who do something."""
    x, y = p["at"]
    z = p.get("z", 0)
    a, up = math.atan2(p["look"][1] - y, p["look"][0] - x), math.radians(p.get("look_up", 0))
    tall = SIT_H if p.get("sit") else PERSON_H
    chest = tall - 0.3
    bpy.ops.mesh.primitive_cylinder_add(radius=0.19, depth=chest, vertices=48, location=(x, y, z + chest / 2))
    body = paint(bpy.context.object, color)
    body.name = name
    head = Vector((x, y, z + tall - 0.14))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, location=head)
    parts = [paint(bpy.context.object, color)]
    parts[0].name = name + " head"
    way = Vector((math.cos(a) * math.cos(up), math.sin(a) * math.cos(up), math.sin(up)))
    bpy.ops.mesh.primitive_cube_add(size=1, location=head + way * 0.13, rotation=(0, -up, a))
    parts.append(paint(bpy.context.object, "face"))
    parts[1].name, parts[1].scale = name + " face", (0.05, 0.17, 0.2)
    for side, s in (("left", 1), ("right", -1)):
        spot = (x - math.sin(a) * 0.22 * s, y + math.cos(a) * 0.22 * s, z + chest - 0.05)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.055, depth=0.68, vertices=24, location=spot)
        arm = paint(bpy.context.object, color)
        arm.name = f"{name} arm {side}"
        for v in arm.data.vertices:
            v.co.z -= 0.34  # turn around the shoulder
        arm.rotation_euler = (math.radians(arms_at(p, 0)) * s, 0, a)
        parts.append(arm)
    ahead, side = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
    if p.get("sit"):
        for s in (1, -1):
            hip = Vector((x, y, z + 0.08)) + side * 0.1 * s
            knee, foot = hip + ahead * 0.46, hip + ahead * 0.52 + Vector((0, 0, 0.05 - z - 0.08))
            for part, (p1, p2) in (("leg", (hip, knee)), ("shin", (knee, foot))):
                bpy.ops.mesh.primitive_cylinder_add(radius=0.075, depth=(p2 - p1).length, vertices=24, location=(p1 + p2) / 2)
                o = paint(bpy.context.object, color)
                o.name, o.rotation_mode = f"{name} {part} {s}", "QUATERNION"
                o.rotation_quaternion = (p2 - p1).to_track_quat("Z", "Y")
                parts.append(o)
    if "cap" in p:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.155, location=head + Vector((0, 0, 0.045)))
        bpy.context.object.scale.z = 0.8
        parts.append(paint(bpy.context.object, p["cap"]))
        parts[-1].name = name + " cap"
        bpy.ops.mesh.primitive_cube_add(size=1, location=head + ahead * 0.2 + Vector((0, 0, 0.06)), rotation=(0, 0, a))
        parts.append(paint(bpy.context.object, p["cap"]))
        parts[-1].name, parts[-1].scale = name + " brim", (0.14, 0.2, 0.015)
        parts[1].location -= Vector((0, 0, 0.05))
        parts[1].scale.z = 0.13
    for o in [body, *parts]:
        for f in o.data.polygons:
            f.use_smooth = o.name[-4:] != "face"
    bpy.context.view_layer.update()
    for o in parts:
        o.parent = body
        o.matrix_parent_inverse = body.matrix_world.inverted()
    return body


def person(name, p, color):
    if p.get("figure"):
        return figure(name, p, color)
    x, y = p["at"]
    z = p.get("z", 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=PERSON_R, depth=PERSON_H, vertices=48, location=(x, y, z + PERSON_H / 2))
    body = paint(bpy.context.object, color)
    body.name = name
    bpy.ops.object.shade_auto_smooth()
    a = math.atan2(p["look"][1] - y, p["look"][0] - x)  # the plate says where the person looks
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x + math.cos(a) * PERSON_R, y + math.sin(a) * PERSON_R, z + PERSON_H - 0.2), rotation=(0, 0, a))
    plate = paint(bpy.context.object, "face")
    plate.name, plate.scale = name + " face", (0.05, 0.24, 0.26)
    plate.parent = body
    plate.matrix_parent_inverse = body.matrix_basis.inverted()
    return body


def aim(cam, pos, target):
    cam.location = pos
    cam.rotation_mode = "QUATERNION"
    cam.rotation_quaternion = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y")


def tube(name, points, color, thick, closed=False):
    data = bpy.data.curves.new(name, "CURVE")
    data.dimensions, data.bevel_depth = "3D", thick
    line = data.splines.new("POLY")
    line.points.add(len(points) - 1)
    line.use_cyclic_u = closed
    for p, q in zip(line.points, points):
        p.co = (*q, 1)
    o = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(o)
    return paint(o, color)


def animate(scene):
    """Everything that happens in the shot: `move`, `flicker`, `turn` and `arms`. One key per frame."""
    fps = scene.get("fps", 24)
    n = round(scene["seconds"] * fps)
    for b in scene["boxes"]:
        if "flicker" in b:
            for o in [o for o in bpy.data.objects if o.name == b["name"] or o.name.startswith(b["name"] + " ")]:
                for i in range(n):
                    paint(o, b.get("color", "grey") if lamp_on(b, i / fps) else "off")
                    o.keyframe_insert("color", frame=i + 1)
    for i, p in enumerate(scene["people"]):
        if "body" in p:
            body.animate("hero" if p.get("hero") else f"person {i + 1}", p, fps, n)
        if "turn" in p:
            o = bpy.data.objects["hero" if p.get("hero") else f"person {i + 1}"]
            for k in range(n):
                o.rotation_euler.z = math.radians(turn_at(p, k / fps))
                o.keyframe_insert("rotation_euler", frame=k + 1)
        if "arms" in p:
            for side, s in (("left", 1), ("right", -1)):
                o = bpy.data.objects[("hero" if p.get("hero") else f"person {i + 1}") + f" arm {side}"]
                for k in range(n):
                    o.rotation_euler.x = math.radians(arms_at(p, k / fps)) * s
                    o.keyframe_insert("rotation_euler", frame=k + 1)
    for a, b in zip(solids(scene, 0), solids(scene, 1)):
        if a[1] == b[1]:
            continue
        o = bpy.data.objects[a[0]]
        start, way = o.location.copy(), Vector(b[1]) - Vector(a[1])
        for i in range(n):
            o.location = start + way * (i / (n - 1))
            o.keyframe_insert("location", frame=i + 1)


def film(scene, cam, path):
    """Camera keys: place, direction, lean, lens and focus."""
    last, c = None, scene["camera"]
    cam.data.sensor_width = sensor_of(c)
    if c.get("show_focus"):
        cam.data.dof.use_dof, cam.data.dof.aperture_fstop = True, c.get("aperture", 2.8)
    for n, (pos, target) in enumerate(path, 1):
        aim(cam, pos, target)
        t = (n - 1) / (len(path) - 1)
        cam.rotation_quaternion @= Quaternion((0, 0, 1), -math.radians(roll_at(c, t * scene["seconds"])))
        if last and last.dot(cam.rotation_quaternion) < 0:
            cam.rotation_quaternion.negate()  # the short way round, no flips
        last = cam.rotation_quaternion.copy()
        cam.data.lens = lens_at(c, t, scene["seconds"])
        cam.keyframe_insert("location", frame=n)
        cam.keyframe_insert("rotation_quaternion", frame=n)
        cam.data.keyframe_insert("lens", frame=n)
        if c.get("show_focus"):
            cam.data.dof.focus_distance = min(focus_at(scene, t) or 1000, 1000)
            cam.data.dof.keyframe_insert("focus_distance", frame=n)


def cut_open(scene):
    """Names of the boxes with `cut`: walls and roofs that hide the inside in the view from outside."""
    return [o for o in bpy.data.objects if any(b.get("cut") and (o.name == b["name"] or o.name.startswith(b["name"] + " ")) for b in scene["boxes"])]


def candy(scene_shading):
    """Every part gets its own pastel colour, like the Random colour view in Blender. The floor stays dark."""
    scene_shading.color_type = "OBJECT"
    things = sorted((o for o in bpy.data.objects if o.type == "MESH"), key=lambda o: o.name)
    for i, o in enumerate(things):
        o.color = (0.10, 0.22, 0.24, 1) if o.name == "floor" else (*CANDY[i * 5 % 6 if i % 2 else i % 6], 1)


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    file = Path(args[0]).resolve()
    scene = load(file)
    bad = problems(scene)
    for b in bad:
        print("PROBLEM:", b)
    if bad and "--force" not in args:
        sys.exit(1)
    for w in [] if bad else warnings(scene):
        print("WARNING:", w)

    out = ROOT / "out" / file.stem
    out.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    far = scene.get("ground", 40)
    box("floor", (-far, -far, -0.1), (far, far, 0), "floor")
    things = solids(scene)
    for name, lo, hi, color, kind in things:
        if kind == "box":
            o = box(name, lo, hi, color)
            b = next(b for b in scene["boxes"] if name in (b["name"], *(f"{b['name']} {i + 1}" for i in range(b.get("copies", 1)))))
            if "shape" in b:
                shapes.dress(o, b, paint)
    for (name, *_, color, _), p in zip([t for t in things if t[4] == "person"], scene["people"]):
        body.build(name, p, color, paint, file.parent) if "body" in p else person(name, p, color)
    animate(scene)

    s = bpy.context.scene
    r = s.render
    path = frames(scene)
    (r.resolution_x, r.resolution_y), r.fps = scene.get("size", [1280, 720]), scene.get("fps", 24)
    s.frame_start, s.frame_end = 1, len(path)
    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    cam.data.sensor_fit, cam.data.clip_end = "AUTO", 5 * far
    bpy.context.collection.objects.link(cam)
    film(scene, cam, path)

    r.engine = "BLENDER_WORKBENCH"
    shade = s.display.shading
    shade.light, shade.color_type = "STUDIO", "OBJECT"
    shade.show_shadows, shade.show_cavity = True, True
    shade.shadow_intensity = 0.35
    s.view_settings.view_transform = "Standard"
    s.world = bpy.data.worlds.new("world")
    s.world.color = (0.05, 0.05, 0.055)

    if any("body" in p for p in scene["people"]):
        body.materials()
        shade.color_type = "TEXTURE"

    # Seen from outside: where the camera starts (yellow), its path and its end (red).
    extra = [tube("path", [p for p, _ in path[::3]] + [path[-1][0]], "red", 0.035)]
    for n, color in ((1, "yellow"), (len(path), "red")):
        s.frame_set(n)
        m = cam.matrix_world.copy()
        corners = [m @ (c * 1.1) for c in cam.data.view_frame(scene=s)]
        extra.append(tube("frame", corners, color, 0.03, True))
        extra += [tube("ray", [m.translation, c], color, 0.012) for c in corners]
    if shade.color_type == "TEXTURE":
        body.materials()
    v = scene["overview"]
    eye = bpy.data.objects.new("overview", bpy.data.cameras.new("overview"))
    eye.data.lens, eye.data.clip_end = 35, 300
    bpy.context.collection.objects.link(eye)
    aim(eye, v["at"], v["aim"])
    s.camera = eye
    r.image_settings.file_format = "PNG"
    r.filepath = str(out / "overview.png")
    for o in cut_open(scene):
        o.hide_render = True
    bpy.ops.render.render(write_still=True)
    for o in cut_open(scene):
        o.hide_render = False
    for o in [*extra, eye]:
        bpy.data.objects.remove(o)

    s.camera = cam
    shade.use_dof = bool(scene["camera"].get("show_focus"))
    for name, n in (("start", 1), ("middle", (len(path) + 1) // 2), ("end", len(path))):
        s.frame_set(n)
        r.filepath = str(out / f"{name}.png")
        bpy.ops.render.render(write_still=True)
    if hasattr(r.image_settings, "media_type"):
        r.image_settings.media_type = "VIDEO"
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format, r.ffmpeg.codec, r.ffmpeg.constant_rate_factor = "MPEG4", "H264", "HIGH"
    r.use_file_extension = False
    r.filepath = str(out / "blockout.mp4")
    bpy.ops.render.render(animation=True)
    if "--candy" in args:
        candy(shade)
        r.filepath = str(out / "candy.mp4")
        bpy.ops.render.render(animation=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "scene.blend"))
    print(f"DONE: {out} ({scene['seconds']} s, {len(path)} frames)")


if __name__ == "__main__":
    main()
