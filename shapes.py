"""Boxes that look like something: `"shape": "cross" | "stone" | "angel" | "tree" | "puddle" | "wheel" | "arch" | "house" | "dome"`. The check still uses the box."""
import math
import random

import bpy


def slab(outline):
    """A flat outline (x, z) gets the depth of the box."""
    n = len(outline)
    verts = [(x, y, z) for y in (-0.5, 0.5) for x, z in outline]
    return verts, [tuple(range(n)), tuple(reversed(range(n, 2 * n)))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]


def cross():
    a, lo, hi = 0.17, 0.2, 0.36  # half post, arms from the middle up
    return slab([(-a, -0.5), (a, -0.5), (a, lo - 0.06), (0.5, lo - 0.06), (0.5, hi - 0.06), (a, hi - 0.06), (a, 0.5), (-a, 0.5), (-a, hi - 0.06), (-0.5, hi - 0.06), (-0.5, lo - 0.06), (-a, lo - 0.06)])


def stone():
    return slab([(-0.5, -0.5), (0.5, -0.5)] + [(0.5 * math.cos(a), 0.18 + 0.32 * math.sin(a)) for a in (math.pi * i / 16 for i in range(17))])


def angel():
    half = [(0.24, -0.5), (0.16, -0.16), (0.28, -0.36), (0.44, -0.1), (0.5, 0.24), (0.36, 0.42), (0.13, 0.26), (0.07, 0.31), (0.1, 0.4), (0.06, 0.48)]
    outline = half + [(0, 0.5)] + [(-x, z) for x, z in reversed(half)]
    return slab(outline)


def puddle(rnd):
    n = 28
    edge = [0.36 + 0.14 * rnd.random() for _ in range(n)]
    edge = [(edge[i - 1] + edge[i] + edge[(i + 1) % n]) / 3 for i in range(n)]
    ring = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i, r in enumerate(edge)]
    return [(x, y, 0.5) for x, y in ring], [tuple(range(n))]


def wheel():
    n = 32
    ring = [(0.5 * math.cos(2 * math.pi * i / n), 0.5 * math.sin(2 * math.pi * i / n)) for i in range(n)]
    verts, faces = slab(ring)
    return [(y, x, z) for x, y, z in verts], faces


def arch(high):
    """A wall with a round opening at the bottom. `high` is the part of the height that the opening takes."""
    return slab([(-0.5, 0.5)] + [(-0.5 * math.cos(math.pi * i / 24), -0.5 + high * math.sin(math.pi * i / 24)) for i in range(25)] + [(0.5, 0.5)])


def dome():
    rings = [(0.5, 0.0), (0.56, 0.12), (0.5, 0.3), (0.3, 0.45), (0.13, 0.52), (0.16, 0.6), (0.1, 0.7), (0.03, 0.8), (0.015, 1.0)]
    n = 20
    verts = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z - 0.5) for r, z in rings for i in range(n)]
    return verts, [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(rings) - 1) for i in range(n)]


def house(o, b, paint):
    """Windows on the two long sides and a red roof. The street runs along y."""
    (x, y), (w, d, h), z = b["at"], b["size"], b.get("z", 0)
    x, y = o.location.x, o.location.y
    verts, faces = [], []
    floors, across = max(int((h - 1) / 3.3), 1), max(int(d / 2.6), 1)
    for side in (-1, 1):
        for f in range(floors):
            for c in range(across):
                wy, wz, wx = y + d * ((c + 0.5) / across - 0.5), z + 1.2 + 3.3 * f, x + side * (w / 2 + 0.03)
                k, tall = len(verts), 2.3 if f == 0 else 1.8
                verts += [(wx, wy - 0.55, wz), (wx, wy + 0.55, wz), (wx, wy + 0.55, wz + tall), (wx, wy - 0.55, wz + tall)]
                faces.append((k, k + 1, k + 2, k + 3))
    roof = [(x - w / 2 - 0.4, y - d / 2, z + h), (x + w / 2 + 0.4, y - d / 2, z + h), (x, y - d / 2, z + h + 3.4), (x - w / 2 - 0.4, y + d / 2, z + h), (x + w / 2 + 0.4, y + d / 2, z + h), (x, y + d / 2, z + h + 3.4)]
    for name, v, f, color in ((" windows", verts, faces, "dark"), (" roof", roof, [(0, 1, 2), (5, 4, 3), (1, 4, 5, 2), (0, 2, 5, 3)], "brick")):
        data = bpy.data.meshes.new(o.name + name)
        data.from_pydata(v, [], f)
        new = bpy.data.objects.new(o.name + name, data)
        bpy.context.collection.objects.link(new)
        paint(new, color)


def tree(o, b, rnd, paint):
    """Bare branches that leave the box of the trunk. They start high, away from the camera."""
    x, y = o.location.x, o.location.y
    z, high, thick = b.get("z", 0), b["size"][2], b["size"][0] / 2
    data = bpy.data.curves.new(o.name + " branches", "CURVE")
    data.dimensions, data.bevel_depth, data.bevel_resolution = "3D", 1, 2

    def grow(at, way, length, r, deep):
        line, points = data.splines.new("POLY"), [(at, r)]
        for i in range(4):
            way = [w + rnd.uniform(-0.22, 0.22) for w in way]
            size = math.sqrt(sum(w * w for w in way))
            at = [a + w / size * length / 4 for a, w in zip(at, way)]
            points.append((at, r * (1 - 0.13 * (i + 1))))
            if deep and i:
                grow(at, [w * 0.6 + rnd.uniform(-0.9, 0.9) for w in way], length * 0.62, r * 0.5, deep - 1)
        line.points.add(len(points) - 1)
        for p, (q, radius) in zip(line.points, points):
            p.co, p.radius = (*q, 1), radius

    for i in range(6):
        a = 2 * math.pi * (i + rnd.random()) / 6
        grow([x, y, z + high * (0.7 + 0.05 * i)], [math.cos(a), math.sin(a), 0.75], high * 0.75, thick * 0.6, 2)
    twigs = bpy.data.objects.new(data.name, data)
    bpy.context.collection.objects.link(twigs)
    paint(twigs, b.get("color", "grey"))


def dress(o, b, paint):
    """Puts the shape into the box `o`."""
    rnd, kind = random.Random(o.name), b["shape"]
    if kind == "tree":
        return tree(o, b, rnd, paint)
    if kind == "house":
        return house(o, b, paint)
    verts, faces = {"cross": cross, "stone": stone, "angel": angel, "wheel": wheel, "dome": dome, "puddle": lambda: puddle(rnd), "arch": lambda: arch(b.get("open", 0.5))}[kind]()
    data = bpy.data.meshes.new(o.name)
    data.from_pydata(verts, [], faces)
    o.data = data
    if "lean" in b:  # old stones do not stand straight; turn around the foot
        a = math.radians(b["lean"])
        h = o.scale.z / 2
        o.rotation_euler.y = a
        o.location.x += h * math.sin(a)
        o.location.z -= h * (1 - math.cos(a))
