import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from film import price, ratio, request  # noqa: E402
from montage import look_at  # noqa: E402
from prompt import prompt  # noqa: E402
from moves import page, scenes as move_scenes  # noqa: E402
from scene import POSES, arms_at, camera_at, frames, in_view, lamp_on, lens_at, load, pose_at, problems, solids, turn_at  # noqa: E402

BASE = {
    "seconds": 2,
    "boxes": [{"name": "table", "at": [0, 3], "size": [1, 1, 1]}],
    "people": [{"at": [0, 5], "look": [0, 0], "hero": True}],
    "camera": {"lens": 30, "start": {"at": [0, -4, 1.6], "aim": [0, 5, 1.5]}, "end": {"at": [0, 0, 1.6], "aim": [0, 5, 1.5]}},
}


class Checks(unittest.TestCase):
    def broken(self, change, text):
        s = copy.deepcopy(BASE)
        change(s)
        self.assertTrue(any(text in p for p in problems(s)), problems(s))

    def test_good_scene(self):
        self.assertEqual(problems(BASE), [])

    def test_examples_are_clean(self):
        for f in (ROOT / "scenes").glob("*.json"):
            self.assertEqual(problems(load(f)), [], f.name)

    def test_finds_mistakes(self):
        self.broken(lambda s: s["people"][0].pop("hero"), "exactly one hero")
        self.broken(lambda s: s["people"].append({"at": [0, 3], "look": [0, 0]}), "cuts through")
        self.broken(lambda s: s["boxes"].append({"name": "cup", "at": [0, 3], "size": [0.1, 0.1, 0.1], "z": 1.3}), "cup floats")
        self.broken(lambda s: s["camera"]["end"].update(at=[0, 3, 0.8]), "camera goes into table")
        self.broken(lambda s: s["camera"]["end"].update(aim=[0, -9, 1.5]), "not in the last frame")

    def test_box_may_stand_on_box(self):
        s = copy.deepcopy(BASE)
        s["boxes"].append({"name": "cup", "at": [0, 3], "size": [0.1, 0.1, 0.1], "z": 1})
        self.assertEqual(problems(s), [])

    def test_copies(self):
        s = copy.deepcopy(BASE)
        s["boxes"][0].update(copies=3, step=[2, 0])
        self.assertEqual([x[0] for x in solids(s)], ["table 1", "table 2", "table 3", "hero"])

    def test_camera_is_soft_at_both_ends(self):
        p = [f[0][1] for f in frames(BASE)]
        self.assertEqual((p[0], round(p[-1], 9)), (-4, 0))
        steps = [b - a for a, b in zip(p, p[1:])]
        self.assertLess(steps[0], max(steps) / 20)
        self.assertLess(steps[-1], max(steps) / 20)

    def test_orbit_keeps_distance(self):
        cam = {"orbit": {"center": [1, 2, 1.4], "radius": 3, "height": 1.5, "from": 0, "to": 180}}
        for t in (0, 0.3, 1):
            (x, y, _), _ = camera_at(cam, t)
            self.assertAlmostEqual((x - 1) ** 2 + (y - 2) ** 2, 9)

    def test_moving_things_are_checked(self):
        self.broken(lambda s: s["people"].append({"at": [-3, 3], "look": [0, 3], "move": [6, 0]}), "cuts through")
        self.broken(lambda s: s["boxes"].append({"name": "car", "at": [6, -2], "size": [1, 1, 2], "move": [-12, 0]}), "camera goes into car")

    def test_things_may_hang(self):
        s = copy.deepcopy(BASE)
        s["boxes"] += [{"name": "post", "at": [3, 3], "size": [0.2, 0.2, 3]}, {"name": "roof", "at": [2, 3], "size": [4, 2, 0.2], "z": 3}, {"name": "clock", "at": [1, 3], "size": [0.5, 0.2, 0.5], "z": 2.5}]
        self.assertEqual(problems(s), [])

    def test_things_happen_on_time(self):
        lamp = {"flicker": [[1, 1.2], [3, 3.1]]}
        self.assertEqual([lamp_on(lamp, t) for t in (0, 1, 1.1, 1.2, 3.05, 4)], [True, False, False, True, False, True])
        man = {"arms": [2, 4]}
        self.assertEqual((arms_at(man, 0), arms_at(man, 3), arms_at(man, 9), arms_at({}, 3)), (6, 47, 88, 6))
        self.assertEqual([turn_at({"turn": [2, 4, 60]}, t) for t in (0, 3, 9)] + [turn_at({}, 3)], [0, 30, 60, 0])
        self.assertEqual((lens_at({"lens": 30, "zoom_to": 40}, 0), lens_at({"lens": 30, "zoom_to": 40}, 1), lens_at({"lens": 30}, 1)), (30, 40, 30))

    def test_path_goes_through_its_points(self):
        keys = [[0, [0, -8, 1.5], [0, -7, 0]], [4, [0, -5, 1.5], [0, -2, 0]], [10, [0, -2, 1.3], [0, 0, 1.2]]]
        for sec, at, look in keys:
            for got, want in zip(camera_at({"path": keys}, sec / 10), (at, look)):
                for g, w in zip(got, want):
                    self.assertAlmostEqual(g, w)
        y = [camera_at({"path": keys}, i / 100)[0][1] for i in range(101)]
        self.assertTrue(all(b > a for a, b in zip(y, y[1:])))

    def test_only_flying_things_may_float(self):
        self.broken(lambda s: s["boxes"].append({"name": "bird", "at": [9, 9], "size": [1, 1, 0.1], "z": 9}), "bird floats")
        s = copy.deepcopy(BASE)
        s["boxes"].append({"name": "bird", "at": [9, 9], "size": [1, 1, 0.1], "z": 9, "fly": True, "copies": 2, "step": [2, 0]})
        self.assertEqual(problems(s), [])

    def test_handheld_is_small_and_repeats(self):
        s = copy.deepcopy(BASE)
        s["camera"]["handheld"] = 1
        self.assertEqual(frames(s), frames(s))
        off = [max(abs(a - b) for a, b in zip(p, q)) for (p, _), (q, _) in zip(frames(s), frames(BASE))]
        self.assertTrue(0.01 < max(off) <= 0.03, max(off))

    def test_prompt_without_picture(self):
        self.assertNotIn("@image1", prompt(load(ROOT / "scenes" / "market.json"), picture=False))

    def test_price_matches_real_bills(self):
        for model, seconds, paid in (("seedance", 4, 0.520), ("seedance", 6, 0.779), ("happywan", 10, 0.842)):
            self.assertAlmostEqual(price(model, "480p", seconds), paid, delta=0.01)

    def test_request_fits_the_model(self):
        s = load(ROOT / "scenes" / "station.json")
        self.assertEqual(ratio(s), "21:9")
        _, a = request("seedance", s, "480p", "VIDEO")
        _, b = request("happywan", s, "480p", "VIDEO", ["PICTURE"])
        self.assertIn("@Video 1", a["prompt"])
        self.assertNotIn("Image 1", a["prompt"])
        self.assertIn("Image 1", b["prompt"])
        self.assertNotIn("@", b["prompt"])
        self.assertEqual((a["resolution"], b["resolution"], b["reference_images"]), ("480p", "480P", ["PICTURE"]))

    def test_more_pictures(self):
        s = load(ROOT / "scenes" / "station.json")
        s["story"]["pictures"] = [{"file": "a.jpg", "shows": "the front"}, {"file": "b.jpg", "shows": "the back"}]
        _, a = request("seedance", s, "480p", "VIDEO", ["A", "B"])
        _, b = request("happywan", s, "480p", "VIDEO", ["A", "B"])
        self.assertIn("- @Image 2: the back", a["prompt"])
        self.assertIn("- Image 2: the back", b["prompt"])
        self.assertEqual(b["reference_images"], ["A", "B"])

    def test_poses_come_in_time(self):
        p = {"poses": [[1, "guard", 1], [2, "punch left"]]}
        self.assertEqual(pose_at(p, 0), POSES["rest"])
        self.assertAlmostEqual(pose_at(p, 0.5)["twist"], POSES["guard"]["twist"] / 2)
        self.assertEqual(round(pose_at(p, 1.5)["left"][0], 6), POSES["guard"]["left"][0])
        self.assertEqual(round(pose_at(p, 9)["left"][0], 6), POSES["punch left"]["left"][0])
        self.assertEqual(pose_at({}, 3), POSES["rest"])

    def test_camera_travels_along(self):
        s = copy.deepcopy(BASE)
        s["camera"]["follow"] = [0, 12]
        a, b = frames(BASE), frames(s)
        self.assertEqual(b[0], a[0])
        self.assertAlmostEqual(b[-1][0][1] - a[-1][0][1], 12)
        self.assertAlmostEqual(b[-1][1][1] - a[-1][1][1], 12)

    def test_unknown_pose(self):
        self.broken(lambda s: s["people"][0].update(poses=[[1, "salto"]]), "no pose called salto")

    def test_montage_cuts_and_slides(self):
        keys = [[0, 0], [1, 0], [1, 1], [2, 1], [3, 0.5]]
        self.assertEqual([look_at(t, keys) for t in (0.5, 1, 1.5, 2.5, 3, 9)], [0, 1, 1, 0.75, 0.5, 0.5])

    def test_quick_zoom(self):
        cam = {"lens": 24, "zoom_to": 85, "zoom_at": [1.6, 1.9]}
        self.assertEqual([lens_at(cam, t / 4, 4) for t in (0, 1.6, 1.95, 4)], [24, 24, 85, 85])

    def test_camera_moves(self):
        data = load(ROOT / "moves.json")
        for name, s in move_scenes(data):
            self.assertEqual(problems(s), [], name)
        self.assertEqual((ROOT / "docs" / "camera-moves.md").read_text(encoding="utf8"), page(data), "run python moves.py")

    def test_view(self):
        self.assertTrue(in_view((0, 0, 1), (0, 5, 1), (0, 9, 1), 30, 16 / 9))
        self.assertFalse(in_view((0, 0, 1), (0, 5, 1), (0, -9, 1), 30, 16 / 9))
        self.assertFalse(in_view((0, 0, 1), (0, 5, 1), (0, 5, 4), 30, 16 / 9))

    def test_prompt_matches_scene(self):
        for f in (ROOT / "scenes").glob("*.json"):
            s = load(f)
            text = prompt(s)
            self.assertIn(f"{s['seconds']} seconds", text)
            for need in ("@video1", "@image1", *s["story"]["means"]):
                self.assertIn(need, text)


if __name__ == "__main__":
    unittest.main()
