"""Opens Blender and builds the scene piece by piece, then plays the camera move. Only for looking, it saves nothing.

blender --factory-startup --python watch.py -- scenes/market.json
"""
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blockout import aim, animate, box, cut_open, film, person, tube  # noqa: E402
from scene import frames, load, solids  # noqa: E402

scene = load(sys.argv[sys.argv.index("--") + 1])
path = frames(scene)


def view():
    win = bpy.context.window_manager.windows[0]
    area = next(a for a in win.screen.areas if a.type == "VIEW_3D")
    return win, area, next(r for r in area.regions if r.type == "WINDOW")


def setup():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    _, area, _ = view()
    v = area.spaces.active
    v.shading.type, v.shading.light, v.shading.color_type = "SOLID", "STUDIO", "OBJECT"
    v.shading.show_shadows = v.shading.show_cavity = True
    v.lens, v.clip_end, v.show_region_ui = 35, 300, False
    v.overlay.show_relationship_lines = v.overlay.show_floor = False
    eye = bpy.data.objects.new("eye", None)
    aim(eye, scene["overview"]["at"], scene["overview"]["aim"])
    r = v.region_3d
    r.view_perspective, r.view_rotation = "PERSP", eye.rotation_quaternion
    r.view_distance = (eye.location - type(eye.location)(scene["overview"]["aim"])).length
    r.view_location = scene["overview"]["aim"]
    box("floor", (-40, -40, -0.1), (40, 40, 0), "floor")


def camera():
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = scene.get("size", [1280, 720])
    s.render.fps, s.frame_start, s.frame_end = scene.get("fps", 24), 1, len(path)
    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    bpy.context.collection.objects.link(cam)
    s.camera = cam
    film(scene, cam, path)
    tube("path", [p for p, _ in path[::3]] + [path[-1][0]], "red", 0.03)
    animate(scene)
    s.frame_set(1)


def look_through():
    bpy.data.objects["path"].hide_set(True)
    for o in cut_open(scene):
        o.display_type = "TEXTURED"
    view()[1].spaces.active.region_3d.view_perspective = "CAMERA"
    bpy.ops.view3d.view_center_camera()
    bpy.ops.screen.animation_play()


steps = [(setup, 1.5)]
people = iter(scene["people"])
for name, lo, hi, color, kind in solids(scene):
    if kind == "box":
        steps.append((lambda a=(name, lo, hi, color): box(*a), 0.45))
    else:
        steps.append((lambda a=(name, next(people), color): person(*a), 0.7))
steps += [(camera, 1), (bpy.ops.screen.animation_play, 2 * scene["seconds"]), (bpy.ops.screen.animation_cancel, 0.5), (look_through, None)]
todo = iter(steps)


def tick():
    do, wait = next(todo)
    win, area, region = view()
    with bpy.context.temp_override(window=win, area=area, region=region):
        do()
        if view()[1].spaces.active.region_3d.view_perspective != "CAMERA":
            for o in cut_open(scene):
                o.display_type = "WIRE"
        bpy.ops.object.select_all(action="DESELECT") if bpy.data.objects else None
    area.tag_redraw()
    return wait


bpy.context.preferences.view.show_splash = False
bpy.app.timers.register(tick, first_interval=3)
