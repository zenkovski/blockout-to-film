"""Scene maths and checks. No Blender needed here, so the tests run anywhere."""
import json
import math

PERSON_H, PERSON_R, SIT_H = 1.75, 0.24, 0.92
EPS = 0.005
# Width of the picture on the chip or film, in mm. A small one sees less with the same lens.
SENSORS = {"full_frame": 36.0, "super35": 24.89, "s35": 24.89, "mft": 17.3, "s16": 12.52, "imax": 70.41}
SENSOR_NAMES = {"full_frame": "full frame", "super35": "Super 35", "s35": "Super 35", "mft": "Micro Four Thirds", "s16": "Super 16 film", "imax": "IMAX film"}


def load(path):
    with open(path, encoding="utf8") as f:
        return json.load(f)


def solids(scene, t=0):
    """Every solid thing at time t (0..1) as (name, low corner, high corner, colour, kind). `copies` + `step` make a row of the same box."""
    out = []
    for b in scene["boxes"]:
        (x, y), (w, d, h), z = b["at"], b["size"], b.get("z", 0)
        mx, my = b.get("move", [0, 0])
        x, y = x + mx * t, y + my * t
        for i in range(b.get("copies", 1)):
            sx, sy = b.get("step", [0, 0])
            cx, cy = x + i * sx, y + i * sy
            name = b["name"] + (f" {i + 1}" if b.get("copies", 1) > 1 else "")
            out.append((name, (cx - w / 2, cy - d / 2, z), (cx + w / 2, cy + d / 2, z + h), b.get("color", "grey"), "box"))
    for i, p in enumerate(scene["people"]):
        x, y = (a + m * t for a, m in zip(p["at"], p.get("move", [0, 0])))
        name = "hero" if p.get("hero") else f"person {i + 1}"
        z = p.get("z", 0)
        out.append((name, (x - PERSON_R, y - PERSON_R, z), (x + PERSON_R, y + PERSON_R, z + (SIT_H if p.get("sit") else PERSON_H)), "yellow" if p.get("hero") else "light", "person"))
    return out


def ease(t):
    """0..1 with a soft start and a soft stop."""
    return t * t * t * (t * (6 * t - 15) + 10)


def through(keys, sec):
    """Smooth way through points [second, at, aim]. No stop at the points in the middle."""
    i = max(n for n, k in enumerate(keys[:-1]) if k[0] <= sec or n == 0)
    a, b = keys[i], keys[i + 1]
    before, after = keys[max(i - 1, 0)], keys[min(i + 2, len(keys) - 1)]
    d = b[0] - a[0]
    u = (sec - a[0]) / d
    out = []
    for part in (1, 2):
        spot = []
        for k in range(3):
            p, q = a[part][k], b[part][k]
            m = (q - before[part][k]) / (b[0] - before[0]) * d
            n = (after[part][k] - p) / (after[0] - a[0]) * d
            spot.append((2 * u**3 - 3 * u**2 + 1) * p + (u**3 - 2 * u**2 + u) * m + (3 * u**2 - 2 * u**3) * q + (u**3 - u**2) * n)
        out.append(tuple(spot))
    return tuple(out)


def camera_at(cam, t):
    """Camera position and aim point at time t (0..1)."""
    if "path" in cam:
        return through(cam["path"], t * cam["path"][-1][0])
    k = t if cam.get("steady") else ease(t)
    mix = lambda a, b: tuple(p + (q - p) * k for p, q in zip(a, b))
    if "orbit" in cam:
        o = cam["orbit"]
        a = math.radians(o["from"] + (o["to"] - o["from"]) * k)
        cx, cy, cz = o["center"]
        return (cx + o["radius"] * math.cos(a), cy + o["radius"] * math.sin(a), o["height"]), (cx, cy, cz)
    s, e = cam["start"], cam["end"]
    return mix(s["at"], e["at"]), mix(s["aim"], e["aim"])


def lens_at(cam, t, seconds=1):
    """`zoom_to` changes the lens from `lens` during the shot. `zoom_at` is [start, end] in seconds for a quick zoom."""
    if cam.get("hold_size"):  # dolly zoom: what we aim at keeps its size
        return cam["lens"] * math.dist(*camera_at(cam, t)) / math.dist(*camera_at(cam, 0))
    a, b = cam.get("zoom_at", [0, seconds])
    return cam["lens"] + (cam.get("zoom_to", cam["lens"]) - cam["lens"]) * ease(min(max((t * seconds - a) / (b - a), 0), 1))


def sensor_of(cam):
    """How wide the lens sees, in mm of sensor. An anamorphic lens squeezes a wider view onto the same sensor."""
    return cam.get("sensor_mm", SENSORS[cam.get("sensor", "full_frame")]) * cam.get("anamorphic", 1)


def roll_at(cam, sec):
    """Degrees the camera leans, plus is clockwise. `roll` is one number or a list of [second, degrees]."""
    r = cam.get("roll", 0)
    if not isinstance(r, list):
        return r
    if sec <= r[0][0]:
        return r[0][1]
    for (a, p), (b, q) in zip(r, r[1:]):
        if sec <= b:
            return p + (q - p) * ease((sec - a) / (b - a))
    return r[-1][1]


def focus_distance(scene, what, pos, target, t):
    """Metres from the lens to `what`: "hero", the name of a box, a point, metres, or "background"."""
    if what in ("background", "infinity"):
        return math.inf
    if isinstance(what, (int, float)):
        return what
    if isinstance(what, str):
        low, high = next(s[1:3] for s in solids(scene, t) if s[0] == what)
        what = [(a + b) / 2 for a, b in zip(low, high)]
        if any(s[0] == "hero" and s[1] == low for s in solids(scene, t)):
            what[2] = high[2] - 0.2  # the face
    far = math.dist(pos, target)
    return max(sum((w - p) * (a - p) for w, p, a in zip(what, pos, target)) / far, 0.05)


def focus_at(scene, t):
    """Focus distance at time t (0..1). None = nobody asked for a focus."""
    cam, sec = scene["camera"], t * scene["seconds"]
    if not {"focus_at", "rack_focus", "aperture"} & cam.keys():
        return None
    path = frames(scene)
    pos, target = path[round(t * (len(path) - 1))]
    if "rack_focus" not in cam:
        return focus_distance(scene, cam.get("focus_at", "hero"), pos, target, t)
    rack = cam["rack_focus"]
    a, b = rack["at"]
    k = ease(min(max((sec - a) / (b - a), 0), 1))
    near, far = (1 / focus_distance(scene, rack[x], pos, target, t) for x in ("from", "to"))
    mix = near + (far - near) * k  # a focus ring moves in 1 / distance
    return 1 / mix if mix else math.inf


def dof(scene, t):
    """What is sharp at time t (0..1), in metres from the lens. None without an `aperture`."""
    cam = scene["camera"]
    if "aperture" not in cam:
        return None
    f, s = lens_at(cam, t, scene["seconds"]) / 1000, focus_at(scene, t)
    blur = 0.029 / 1000 * cam.get("sensor_mm", SENSORS[cam.get("sensor", "full_frame")]) / 36
    h = f * f / (cam["aperture"] * blur) + f
    if s >= h:
        return {"near": h / 2 if s == math.inf else s * (h - f) / (h + s - 2 * f), "far": math.inf, "hyperfocal": h}
    return {"near": s * (h - f) / (h + s - 2 * f), "far": s * (h - f) / (h - s), "hyperfocal": h}


def pan_speeds(scene):
    """How fast the view turns, in degrees per second, from frame to frame."""
    way = [[(a - p) / math.dist(pos, aim) for p, a in zip(pos, aim)] for pos, aim in frames(scene)]
    return [math.degrees(2 * math.asin(min(math.dist(a, b) / 2, 1))) * scene.get("fps", 24) for a, b in zip(way, way[1:])]


def lamp_on(b, sec):
    """`flicker` is a list of [off, on] times in seconds."""
    return not any(off <= sec < on for off, on in b.get("flicker", []))


def turn_at(p, sec):
    """How many degrees a person has turned. `turn` is [start, end, degrees], plus is to the person's left."""
    if "turn" not in p:
        return 0
    a, b, deg = p["turn"]
    return deg * ease(min(max((sec - a) / (b - a), 0), 1))


def arms_at(p, sec):
    """Angle of the arms: about 6 degrees down at the sides, 88 wide open. `arms` is [start, end] in seconds."""
    if "arms" not in p:
        return 6
    a, b = p["arms"]
    return 6 + 82 * ease(min(max((sec - a) / (b - a), 0), 1))


# One pose: both fists, both elbows and the upper body. A fist is [x, y, z] in metres (x = forward, y = left, z = up).
# "with" 1 = the fist moves together with the chest, 0 = it goes to a fixed point in front of the person.
# "nod" and "aside" turn only the head, "prop" is the way a thing in the hand points, "sip" 1 = its top is at the mouth.
# "elbow" says where the elbow points. lean = to the left, bend = forward, twist = to the left, in degrees.
REST = {"left": [0.05, 0.31, 0.80], "right": [0.05, -0.31, 0.80], "left with": 1, "right with": 1, "left elbow": [-1, 0.3, 0], "right elbow": [-1, -0.3, 0], "lean": 0, "bend": 0, "twist": 0, "down": 0, "stance": 0, "nod": 0, "aside": 0, "prop": [0, 0, 1], "sip": 0}
GUARD = REST | {"left": [0.29, 0.10, 1.50], "right": [0.21, -0.09, 1.50], "left elbow": [-0.1, 0.35, -1], "right elbow": [-0.1, -0.35, -1], "bend": 6, "twist": -16, "down": 0.05, "stance": 1}
HOLD = REST | {"left": [0.0, 0.476, 1.40], "left with": 0, "left elbow": [-0.4, 0.3, -1], "right": [0.31, -0.24, 1.10], "right elbow": [-0.5, -0.5, -1], "down": 0.04, "stance": 0.35}  # the left hand on a rail
POSES = {
    "hold": HOLD,
    "hold and drink": HOLD | {"right elbow": [0.35, -0.75, -1], "nod": -20, "aside": -8, "bend": -4, "prop": [-0.80, -0.26, -0.54], "sip": 1},
    "hold and cheer": HOLD | {"right": [0.38, -0.36, 1.74], "right elbow": [0, -0.6, -1], "nod": -14, "aside": -28, "twist": -10, "prop": [-0.1, 0.1, 1]},
    "rest": REST,
    "guard": GUARD,
    "show left": REST | {"left": [0.25, -0.09, 1.14], "left elbow": [0.1, 1, -0.4]},
    "show right": REST | {"right": [0.25, 0.09, 1.14], "right elbow": [0.1, -1, -0.4]},
    "slip left": GUARD | {"left": [0.24, 0.17, 1.16], "lean": 23, "bend": 15, "twist": 14, "down": 0.12},
    "slip right": GUARD | {"right": [0.24, -0.17, 1.16], "lean": -23, "bend": 15, "twist": -20, "down": 0.12},
    "uppercut left": GUARD | {"left": [0.40, 0.0, 1.70], "left with": 0, "lean": 4, "bend": 0, "twist": -30, "down": 0.02},
    "uppercut right": GUARD | {"right": [0.40, 0.0, 1.70], "right with": 0, "lean": -4, "bend": 0, "twist": 28, "down": 0.02},
    "punch left": GUARD | {"left": [0.80, 0.03, 1.44], "left with": 0, "left elbow": [0, 0.8, -1], "bend": 9, "twist": -36},
    "punch right": GUARD | {"right": [0.80, -0.03, 1.44], "right with": 0, "right elbow": [0, -0.8, -1], "bend": 9, "twist": 32},
}


def pose_at(p, sec):
    """The pose of a `body`. `poses` is a list of [second when it is reached, name, how long the way takes (0.28)]."""
    now = dict(POSES["rest"])
    for t, name, *way in p.get("poses", []):
        long = way[0] if way else 0.28
        k = ease(min(max((sec - t + long) / long, 0), 1))
        mix = lambda a, b: [mix(x, y) for x, y in zip(a, b)] if isinstance(a, list) else a + (b - a) * k
        now = {key: mix(v, POSES[name][key]) for key, v in now.items()}
    return now


def shake(sec, seed):
    """Slow drift of a hand, about -1..1. Always the same for the same seed."""
    return sum(w * math.sin(2 * math.pi * hz * sec + seed * (3 + 2 * i)) for i, (hz, w) in enumerate(((0.37, 0.55), (0.83, 0.3), (1.9, 0.15))))


def frames(scene):
    cam, fps = scene["camera"], scene.get("fps", 24)
    n, hand = round(scene["seconds"] * fps), cam.get("handheld", 0)
    out, before = [], None
    for i in range(n):
        pos, target = camera_at(cam, i / (n - 1))
        along = [v * i / (n - 1) for v in (*cam.get("follow", [0, 0]), 0)]  # the camera travels with something that moves
        pos, target = (tuple(a + b for a, b in zip(q, along)) for q in (pos, target))
        here, speed = pos, math.dist(pos, before) * fps if before else 0
        before = here
        step = cam.get("walk", 0) * min(speed / 0.6, 1) * abs(math.sin(math.pi * 1.7 * i / fps))  # 1.7 steps in a second
        pos = (pos[0], pos[1], pos[2] + 0.035 * step)
        target = (target[0], target[1], target[2] + 0.02 * step)
        far = math.dist(pos, target)
        pos = tuple(p + hand * 0.03 * shake(i / fps, k + 1) for k, p in enumerate(pos))
        target = tuple(a + hand * 0.008 * far * shake(i / fps, k + 5) for k, a in enumerate(target))
        out.append((pos, target))
    return out


def in_view(pos, aim, point, lens, aspect, sensor=36, roll=0):
    """Is the point inside the picture? Same maths as a Blender camera."""
    f = [a - p for a, p in zip(aim, pos)]
    n = math.sqrt(sum(c * c for c in f))
    f = [c / n for c in f]
    r = (f[1], -f[0], 0)
    m = math.hypot(r[0], r[1]) or 1
    r = (r[0] / m, r[1] / m, 0)
    u = (r[1] * f[2], -r[0] * f[2], r[0] * f[1] - r[1] * f[0])
    d = [a - b for a, b in zip(point, pos)]
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    depth = dot(d, f)
    if depth <= 0:
        return False
    half = sensor / 2 / lens
    wide, tall = (half, half / aspect) if aspect >= 1 else (half * aspect, half)
    x, y, a = dot(d, r) / depth, dot(d, u) / depth, math.radians(roll)
    x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return abs(x) <= wide and abs(y) <= tall


def sees_face(scene, n, path, aspect=None):
    """Is the face of the hero in the picture at frame n? `aspect` = only the middle part, for example 9 / 16."""
    cam, t = scene["camera"], n / (len(path) - 1)
    lo, hi = next(s[1:3] for s in solids(scene, t) if s[0] == "hero")
    face = ((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, hi[2] - 0.2)
    w, h = scene.get("size", [1280, 720])
    full, sensor = w / h, sensor_of(cam)
    if aspect and aspect < full:  # same height, less width
        sensor, full = sensor / max(full, 1) * max(aspect, 1), aspect
    return in_view(*path[n], face, lens_at(cam, t, scene["seconds"]), full, sensor, roll_at(cam, t * scene["seconds"]))


def problems(scene):
    """Mistakes that would cost credits later. Empty list = go."""
    out = [f"there is no pose called {x[1]}" for p in scene["people"] for x in p.get("poses", []) if x[1] not in POSES]
    cam = scene["camera"]
    if cam.get("sensor", "full_frame") not in SENSORS:
        out.append(f"there is no sensor called {cam['sensor']}, use one of {', '.join(SENSORS)}")
    known = {s[0] for s in solids(scene)} | {"background", "infinity"}
    out += [f"the focus is on {w}, but there is nothing with this name" for w in (cam.get("focus_at"), *(cam.get("rack_focus", {}).get(k) for k in ("from", "to"))) if isinstance(w, str) and w not in known]
    if out:
        return out
    heroes = [s for s in solids(scene, 1) if s[0] == "hero"]
    if len(heroes) != 1:
        out.append(f"there must be exactly one hero, found {len(heroes)}")
    flying = {s[0] for s in solids({"boxes": [b for b in scene["boxes"] if b.get("fly")], "people": []})}
    for step in range(13):  # things move, so look at the whole shot
        all_ = solids(scene, step / 12)
        for i, a in enumerate(all_):
            for b in all_[i + 1:]:
                if all(a[1][k] < b[2][k] - EPS and b[1][k] < a[2][k] - EPS for k in range(3)):
                    out.append(f"{a[0]} cuts through {b[0]}")
            if a[1][2] > EPS and a[0] not in flying and not any(
                min(abs(b[2][2] - a[1][2]), abs(b[1][2] - a[2][2])) <= EPS and all(a[1][k] < b[2][k] and b[1][k] < a[2][k] for k in range(2)) for b in all_ if b is not a
            ):
                out.append(f"{a[0]} floats, it stands on nothing and hangs from nothing")
    out = list(dict.fromkeys(out))
    path, hit = frames(scene), set()
    for n, (pos, _) in enumerate(path):
        if pos[2] < 0.1 and "floor" not in hit:
            hit.add("floor")
            out.append(f"the camera goes under the floor at frame {n + 1}")
        for s in solids(scene, n / (len(path) - 1)):
            if s[0] not in hit and all(s[1][k] - 0.1 < pos[k] < s[2][k] + 0.1 for k in range(3)):
                hit.add(s[0])
                out.append(f"the camera goes into {s[0]} at frame {n + 1}")
    if len(heroes) == 1:
        if not sees_face(scene, len(path) - 1, path):
            out.append("the hero's face is not in the last frame")
    return out


def warnings(scene):
    """Things that are allowed but often go wrong in the paid film. Only for a scene without problems."""
    out, cam, path = [], scene["camera"], frames(scene)
    last, fps = len(path) - 1, scene.get("fps", 24)
    steps = range(0, last + 1, 4)
    seen = sum(sees_face(scene, n, path) for n in steps) / len(steps)
    if seen < 0.3:
        out.append(f"the hero's face is in the picture only {seen:.0%} of the time")
    speeds = pan_speeds(scene)
    if max(speeds) > 120:
        out.append(f"the view turns very fast at {speeds.index(max(speeds)) / fps:.1f} s, {max(speeds):.0f} degrees per second, the model may smear it")
    w, h = scene.get("size", [1280, 720])
    tall = 0
    for n in steps:
        lo, hi = next(s[1:3] for s in solids(scene, n / last) if s[0] == "hero")
        far = math.dist(path[n][0], [(a + b) / 2 for a, b in zip(lo, hi)])
        tall = max(tall, (hi[2] - lo[2]) / far * lens_at(cam, n / last, scene["seconds"]) / sensor_of(cam) * max(w / h, 1))
    if tall < 0.08:
        out.append(f"the hero is never taller than {tall:.0%} of the picture, nobody will know the face")
    if "crop" in scene:
        a, b = map(int, scene["crop"].split(":"))
        lost = [n / fps for n in steps if sees_face(scene, n, path) and not sees_face(scene, n, path, a / b)]
        if lost:
            out.append(f"a {scene['crop']} crop from the middle loses the hero's face at {lost[0]:.1f} s")
    if "aperture" in cam and "rack_focus" not in cam:
        sharp, far = dof(scene, 1), focus_distance(scene, "hero", *path[-1], 1)
        if not sharp["near"] <= far <= sharp["far"]:
            out.append(f"the hero is not sharp at the end: {far:.1f} m away, sharp from {sharp['near']:.1f} to {sharp['far']:.1f} m")
    return out
