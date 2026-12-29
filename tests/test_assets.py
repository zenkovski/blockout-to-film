import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assets import files, save, score  # noqa: E402


class Assets(unittest.TestCase):
    def test_name_beats_tags(self):
        tree, chair = {"tags": ["tree"]}, {"tags": ["wood", "tree"]}
        self.assertGreater(score(["tree"], "tree_small", tree), score(["tree"], "chair", chair))
        self.assertEqual(score(["car"], "chair", chair), 0)
        self.assertEqual(score(["tree"], "night_street", {}), 0)

    def test_model_brings_its_pictures(self):
        tree = {"gltf": {"2k": {"gltf": {"url": "a", "include": {"textures/x.jpg": {"url": "b"}}}}}}
        self.assertEqual([p for _, p in files("model", "rock", tree, "2k")], ["rock.gltf", "textures/x.jpg"])

    def test_strange_files_stay_out(self):
        """These must fail before anything is downloaded."""
        with tempfile.TemporaryDirectory() as d:
            for url, path in (("https://dl.polyhaven.org/a", "../a.jpg"), ("https://dl.polyhaven.org/a", "a.exe"), ("https://example.com/a", "a.jpg")):
                with self.assertRaises(ValueError):
                    save(Path(d), {"url": url, "size": 1, "md5": ""}, path)


if __name__ == "__main__":
    unittest.main()
