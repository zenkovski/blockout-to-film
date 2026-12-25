"""A whole person for `"body": {...}`: head, wide T-shirt with prints, arms with elbows, trousers and shoes.

The person looks along +X, left is +Y, all numbers are metres. Prints are pictures that sit on the shirt or the cast.
"""
import math
from pathlib import Path

import bpy
from mathutils import Euler, Matrix, Vector

from scene import pose_at, turn_at

SHIRT = [(0.69, 0.262, 0.205), (0.85, 0.250, 0.176), (1.05, 0.238, 0.152), (1.25, 0.232, 0.140), (1.36, 0.226, 0.126), (1.42, 0.205, 0.110), (1.46, 0.150, 0.096), (1.485, 0.105, 0.086), (1.50, 0.082, 0.078)]
HEAD = [(1.528, 0.050, 0.026, 0.026), (1.540, 0.042, 0.054, 0.044), (1.565, 0.020, 0.080, 0.060), (1.600, 0.006, 0.091, 0.069), (1.640, 0.000, 0.096, 0.075), (1.680, 0.000, 0.098, 0.077), (1.720, -0.004, 0.092, 0.073), (1.750, -0.006, 0.068, 0.054), (1.764, -0.006, 0.030, 0.024)]
UPPER, FORE, SHOULDER = 0.30, 0.25, (0.0, 0.205, 1.405)
FIST, HIP, THIGH, SHIN = FORE + 0.06, 0.86, 0.40, 0.40


def loft(name, rings, color, paint, n=2.0, sides=44, uv=None):
    """Rings of (z, middle x, half depth, half width) become one smooth closed shape."""
    verts, faces = [], []
    for z, cx, rx, ry in rings:
        for i in range(sides):
            c, s = math.cos(2 * math.pi * i / sides), math.sin(2 * math.pi * i / sides)
            verts.append((cx + rx * math.copysign(abs(c) ** (2 / n), c), ry * math.copysign(abs(s) ** (2 / n), s), z))
    for r in range(len(rings) - 1):
        for i in range(sides):
            j = (i + 1) % sides
            faces.append((r * sides + i, r * sides + j, (r + 1) * sides + j, (r + 1) * sides + i))
    faces += [tuple(reversed(range(sides))), tuple(range((len(rings) - 1) * sides, len(rings) * sides))]
    return mesh(name, verts, faces, color, paint, uv)


def mesh(name, verts, faces, color, paint, uv=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    if uv:
        layer = data.uv_layers.new()
        for loop in data.loops:
            layer.data[loop.index].uv = uv(verts[loop.vertex_index])
    for f in data.polygons:
        f.use_smooth = True
    o = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(o)
    return paint(o, color)


def ball(name, at, size, color, paint):
    rings = [(at[2] + size[2] * math.sin(a), at[0], size[0] * math.cos(a), size[1] * math.cos(a)) for a in (math.radians(-88 + 16 * i) for i in range(12))]
    o = loft(name, rings, color, paint, sides=24)
    o.location.y = at[1]
    return o


def shirt_at(z):
    for (z0, w0, d0), (z1, w1, d1) in zip(SHIRT, SHIRT[1:]):
        if z <= z1:
            t = max((z - z0) / (z1 - z0), 0)
            return w0 + (w1 - w0) * t, d0 + (d1 - d0) * t
    return SHIRT[-1][1:]


def on_shirt(y, z, front, gap):
    w, d = shirt_at(z)
    return (1 if front else -1) * (d * (1 - min(abs(y) / w, 0.985) ** 2.6) ** (1 / 2.6) + gap)


def picture(o, file):
    m = bpy.data.materials.new(o.name)
    m.use_nodes = True
    node = m.node_tree.nodes.new("ShaderNodeTexImage")
    node.image = bpy.data.images.load(str(file))
    m.node_tree.nodes.active = node
    o.data.materials.append(m)


def patch(name, file, middle, top, width, front, paint):
    """A picture that follows the shirt."""
    img = bpy.data.images.load(str(file), check_existing=True)
    high, n, k = width * img.size[1] / img.size[0], 28, 36
    side = 1 if front else -1  # seen from behind, the left arm is on the left
    verts = [(on_shirt(y, z, front, 0.004), y, z) for z in (top - high * r / k for r in range(k + 1)) for y in (middle + side * width * (c / n - 0.5) for c in range(n + 1))]
    faces = [(r * (n + 1) + c, r * (n + 1) + c + 1, (r + 1) * (n + 1) + c + 1, (r + 1) * (n + 1) + c) for r in range(k) for c in range(n)]
    o = mesh(name, verts, faces, "black", paint, lambda v: (side * (v[1] - middle) / width + 0.5, 1 - (top - v[2]) / high))
    picture(o, file)
    return o


def ribbon(name, points, color, paint, half=0.009):
    verts = [(x, y + s * half, z) for x, y, z in points for s in (-1, 1)]
    return mesh(name, verts, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(points) - 1)], color, paint)


def empty(name, parent=None, at=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(o)
    o.location, o.parent = at, parent
    return o


def build(name, p, skin, paint, base):
    """`base` is the folder of the scene file, the prints are found from there."""
    look, prints = p["body"], p["body"].get("prints", {})
    root = empty(name, at=(*p["at"], p.get("z", 0)))
    pose = empty(name + " pose", root)
    pose.rotation_euler.z = math.atan2(p["look"][1] - p["at"][1], p["look"][0] - p["at"][0])
    chest = empty(name + " chest", pose, (0, 0, HIP))
    head = empty(name + " head", chest, (0, 0, 1.482 - HIP))
    head.scale = (1.1, 1.1, 1.1)
    parts, top = [], []
    shirt, trousers = look.get("shirt", "black"), look.get("trousers", "dark")
    parts.append(loft(name + " shirt", [(z, 0, d, w) for z, w, d in SHIRT], shirt, paint, n=2.6))
    parts.append(loft(name + " neck", [(1.47, -0.005, 0.06, 0.06), (1.56, 0.0, 0.056, 0.056)], skin, paint))
    for side in ("left", "right"):
        thigh, shin, foot = (empty(f"{name} {part} {side}", pose) for part in ("thigh", "shin", "foot"))
        loft(f"{name} upper leg {side}", [(-THIGH - 0.03, 0, 0.075, 0.072), (-0.2, 0, 0.09, 0.084), (0.06, 0, 0.1, 0.098)], trousers, paint).parent = thigh
        loft(f"{name} lower leg {side}", [(-SHIN - 0.03, 0, 0.078, 0.068), (-0.2, 0, 0.08, 0.072), (0.03, 0, 0.076, 0.073)], trousers, paint).parent = shin
        loft(f"{name} shoe {side}", [(0.0, 0.055, 0.145, 0.05), (0.05, 0.05, 0.14, 0.05), (0.085, 0.02, 0.09, 0.045)], "dark", paint, n=3).parent = foot
    if "back" in prints:
        parts.append(patch(name + " print back", base / prints["back"], 0, 1.428, 0.41, False, paint))
    if "chest" in prints:
        parts.append(patch(name + " print chest", base / prints["chest"], 0.092, 1.365, 0.1, True, paint))
    if "strap" in look:
        for s in (1, -1):
            way = [(1.485 - 0.255 * i / 14, s * (0.078 - 0.066 * i / 14)) for i in range(15)]
            parts.append(ribbon(f"{name} strap {s}", [(on_shirt(y, z, True, 0.008), y, z) for z, y in way], look["strap"], paint))
        parts.append(loft(name + " strap back", [(1.488, -0.004, 0.083, 0.086), (1.51, -0.004, 0.072, 0.074)], look["strap"], paint))
        parts.append(ribbon(name + " clip", [(on_shirt(0, z, True, 0.012), 0, z) for z in (1.232, 1.18)], "lamp", paint, 0.008))

    top.append(loft(name + " skull", HEAD, skin, paint))
    top.append(ball(name + " nose", (0.1, 0, 1.628), (0.02, 0.014, 0.022), skin, paint))
    for s in (1, -1):
        top.append(ball(f"{name} ear {s}", (-0.008, 0.078 * s, 1.635), (0.02, 0.009, 0.03), skin, paint))
        top.append(ball(f"{name} eye {s}", (0.086, 0.031 * s, 1.655), (0.012, 0.013, 0.007), "black", paint))
    if look.get("beard"):
        top.append(ball(name + " moustache", (0.09, 0, 1.603), (0.014, 0.032, 0.009), "black", paint))
        top.append(ball(name + " chin beard", (0.08, 0, 1.549), (0.019, 0.026, 0.014), "black", paint))
    if "beanie" in look:
        c = look["beanie"]
        top.append(loft(name + " beanie", [(1.665, -0.004, 0.105, 0.085), (1.72, -0.006, 0.107, 0.088), (1.76, -0.010, 0.096, 0.08), (1.79, -0.014, 0.068, 0.058), (1.805, -0.016, 0.03, 0.026)], c, paint))
        top.append(loft(name + " beanie edge", [(1.668, -0.004, 0.108, 0.088), (1.674, -0.004, 0.112, 0.092), (1.722, -0.005, 0.112, 0.093), (1.728, -0.005, 0.108, 0.089)], c, paint))
        top.append(ball(name + " hair", (-0.036, 0, 1.615), (0.068, 0.079, 0.072), "black", paint))
    for o in top:
        o.location.z -= 1.5
        o.parent = head

    for side in ("left", "right"):
        arm, fore = empty(f"{name} arm {side}", pose), empty(f"{name} forearm {side}", pose)
        sleeve = loft(f"{name} sleeve {side}", [(-0.27, 0, 0.088, 0.083), (-0.14, 0, 0.088, 0.08), (-0.02, 0, 0.082, 0.07), (0.03, 0, 0.05, 0.035)], shirt, paint)
        skin1 = loft(f"{name} elbow {side}", [(-UPPER - 0.02, 0, 0.046, 0.046), (-0.2, 0, 0.052, 0.052)], skin, paint)
        skin2 = loft(f"{name} wrist {side}", [(-FORE, 0, 0.026, 0.032), (-0.1, 0, 0.041, 0.043), (0.02, 0, 0.044, 0.046)], skin, paint)
        hand = loft(f"{name} hand {side}", [(-FORE - 0.115, 0.004, 0.018, 0.026), (-FORE - 0.09, 0.006, 0.032, 0.042), (-FORE - 0.04, 0.002, 0.03, 0.044), (-FORE + 0.01, 0, 0.025, 0.032)], skin, paint)
        sleeve.parent = skin1.parent = arm
        skin2.parent = hand.parent = fore
        if look.get("cast") == side:
            a, b, r = -FORE - 0.055, -0.045, 0.058
            tube = loft(f"{name} cast {side}", [(a, 0, 0.043, 0.05), (a + 0.01, 0, 0.047, 0.054), (-FORE, 0, 0.044, 0.05), (b - 0.03, 0, 0.054, 0.056), (b, 0, 0.053, 0.055)], "light", paint, uv=lambda v: ((v[2] - a) / (b - a), 0.5 - v[1] / (2 * r)))
            tube.parent = fore
            if "cast" in prints:
                picture(tube, base / prints["cast"])
        elif look.get("bracelet") and look.get("cast") != side:
            loft(f"{name} bracelet {side}", [(-FORE + 0.012, 0, 0.032, 0.038), (-FORE + 0.022, 0, 0.032, 0.038)], look["bracelet"], paint).parent = fore
    for side, thing in p.get("holds", {}).items():
        turned(f"{name} thing {side}", thing, base, paint).parent = empty(f"{name} prop {side}", pose)
    for o in parts:
        o.location.z -= HIP
        o.parent = chest
    hold(name, p, 0)
    return root


def turned(name, thing, base, paint, sides=36):
    """A bottle or a can from one photo: the outline is turned around, the photo lies on the front and on the back.
    `profile` is the radius from the bottom to the top as a part of the height, `grip` is where the hand is, in metres."""
    tall, prof, grip = thing["tall"], thing["profile"], thing.get("grip", thing["tall"] * 0.45)
    wide = max(prof) * tall
    verts = [(r * tall * math.cos(2 * math.pi * i / sides), r * tall * math.sin(2 * math.pi * i / sides), tall * k / (len(prof) - 1) - grip) for k, r in enumerate(prof) for i in range(sides)]
    faces = [(k * sides + i, k * sides + (i + 1) % sides, (k + 1) * sides + (i + 1) % sides, (k + 1) * sides + i) for k in range(len(prof) - 1) for i in range(sides)]
    faces.append(tuple(reversed(range(sides))))
    o = mesh(name, verts, faces, "green", paint)
    layer = o.data.uv_layers.new()
    for f in o.data.polygons:
        front = 1 if f.center.x > 0 else -1
        for i in f.loop_indices:
            v = verts[o.data.loops[i].vertex_index]
            layer.data[i].uv = (0.5 + front * v[1] / wide * 0.47, (v[2] + grip) / tall)
    picture(o, base / thing["picture"])
    return o


def bone(o, start, end):
    """Puts a limb between two points. Its length runs along -Z, its front stays in front, also in a punch."""
    way = (end - start).normalized()
    front = Vector((1, 0, -way.x))
    x = (front - way * front.dot(way)).normalized()
    turn = Matrix((x, (-way).cross(x), -way)).transposed().to_quaternion()
    if o.rotation_mode == "QUATERNION" and o.rotation_quaternion.dot(turn) < 0:
        turn.negate()
    o.rotation_mode, o.location, o.rotation_quaternion = "QUATERNION", start, turn


def joint(start, end, one, two, towards):
    """Where the elbow or the knee is, and where the limb really ends if the goal is too far."""
    way = end - start
    far = min(max(way.length, abs(one - two) + 0.02), (one + two) * 0.995)
    way.normalize()
    side = (towards - way * towards.dot(way)).normalized()
    along = (one * one - two * two + far * far) / (2 * far)
    return start + way * along + side * math.sqrt(max(one * one - along * along, 0)), start + way * far


def hold(name, p, sec):
    """The whole person at one moment. The head turns a little earlier than the body and keeps looking ahead."""
    get = lambda part: bpy.data.objects[f"{name} {part}"]
    q = pose_at(p, sec)
    low = q["down"] + q["stance"] * 0.012 * math.sin(2 * math.pi * 2.1 * sec)  # light on the feet
    chest = get("chest")
    chest.location = (0, 0.004 * q["lean"], HIP - low)
    chest.rotation_euler = [math.radians(v) for v in (-q["lean"], q["bend"], q["twist"])]
    place = Matrix.Translation(chest.location) @ Euler(chest.rotation_euler).to_matrix().to_4x4() @ Matrix.Translation((0, 0, -HIP))
    early = min(max(turn_at(p, sec + 0.4) - turn_at(p, sec), -60), 60)
    get("head").rotation_euler = [math.radians(v) for v in (0.6 * q["lean"], -0.8 * q["bend"] + q["nod"], early - q["twist"] + q["aside"])]
    for side, s in (("left", 1), ("right", -1)):
        shoulder = place @ Vector((SHOULDER[0], SHOULDER[1] * s, SHOULDER[2]))
        goal = Vector(q[side])
        goal = goal.lerp(place @ goal, q[side + " with"])
        thing = p.get("holds", {}).get(side)
        if thing and q["sip"]:
            head = get("head")
            mouth = place @ (Vector((0, 0, 1.482)) + head.rotation_euler.to_matrix() @ Vector((0.112, 0, 0.09)))
            goal = goal.lerp(mouth - Vector(q["prop"]).normalized() * (thing["tall"] - thing.get("grip", thing["tall"] * 0.45)), q["sip"])
        elbow, fist = joint(shoulder, goal, UPPER, FIST, place.to_3x3() @ Vector(q[side + " elbow"]))
        bone(get(f"arm {side}"), shoulder, elbow)
        bone(get(f"forearm {side}"), elbow, fist)
        if thing:
            up = Vector(q["prop"]).normalized()
            bone(get(f"prop {side}"), fist, fist - up)
            front = Vector((0.9, -0.44, 0))
            front = (front - up * front.dot(up)).normalized()
            get(f"prop {side}").rotation_quaternion = Matrix((front, up.cross(front), up)).transposed().to_quaternion()
        foot = Vector((0.19 * s * q["stance"], s * (0.11 + 0.06 * q["stance"]), 0.08))
        hip = chest.matrix_basis.to_translation() + Vector((0, 0.1 * s, 0))
        knee, ankle = joint(hip, foot, THIGH, SHIN, Vector((1, 0.25 * s, 0)))
        bone(get(f"thigh {side}"), hip, knee)
        bone(get(f"shin {side}"), knee, ankle)
        get(f"foot {side}").location = (foot.x, foot.y, 0)
        get(f"foot {side}").rotation_euler.z = math.radians(-(12 if s > 0 else 42) * q["stance"])


def animate(name, p, fps, n):
    limbs = [f"{part} {side}" for part in ("arm", "forearm", "thigh", "shin") for side in ("left", "right")]
    limbs += [f"prop {side}" for side in p.get("holds", {})]
    for i in range(n):
        hold(name, p, i / fps)
        for part in ("chest", "head", "foot left", "foot right", *limbs):
            o = bpy.data.objects[f"{name} {part}"]
            o.keyframe_insert("location", frame=i + 1)
            o.keyframe_insert("rotation_quaternion" if part in limbs else "rotation_euler", frame=i + 1)


def materials():
    """Workbench shows pictures only through materials, so every other object gets a plain one in its own colour."""
    plain = {}
    for o in bpy.data.objects:
        if o.type in ("MESH", "CURVE") and not o.data.materials:
            key = tuple(o.color)
            if key not in plain:
                plain[key] = bpy.data.materials.new("plain")
                plain[key].diffuse_color = key
            o.data.materials.append(plain[key])
