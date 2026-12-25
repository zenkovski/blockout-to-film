import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
try:
    import cv2
    import numpy as np
    from reference import compare, cuts, movement
except ImportError:
    cv2 = None


@unittest.skipIf(cv2 is None, "needs opencv-python and numpy")
class Reading(unittest.TestCase):
    def picture(self, seed):
        noise = np.random.default_rng(seed).integers(0, 255, (60, 90, 3), np.uint8)
        return cv2.resize(noise, (1440, 960), interpolation=cv2.INTER_CUBIC)

    def film(self, right=0, zoom=1.0, roll=0.0, n=13, seed=1):
        """A camera that looks at a flat picture. Per frame: pixels to the right, zoom, degrees clockwise."""
        out = []
        for i in range(n):
            m = cv2.getRotationMatrix2D((720 + right * i, 480), roll * i, zoom ** i)  # OpenCV turns the picture counterclockwise
            m[:, 2] += (240 - 720 - right * i, 135 - 480)
            out.append(cv2.warpAffine(self.picture(seed), m, (480, 270)))
        return out

    def test_directions(self):
        for change, column in (({"right": 5}, 1), ({"zoom": 1.02}, 3), ({"roll": 1.5}, 4)):
            row = movement(self.film(**change), 0, 13)[0]
            self.assertGreater(row[column], 8, change)
            self.assertTrue(all(abs(row[c]) < 3 for c in (1, 2, 3, 4) if c != column), row)

    def test_cut(self):
        pics = self.film(right=3)
        self.assertEqual(cuts(pics), [])
        dark = [(p * 0.4).astype(np.uint8) for p in self.film(right=3, seed=2)]
        self.assertEqual(cuts(pics + dark), [13])

    def test_compare(self):
        a, b = movement(self.film(right=5), 0, 13), movement(self.film(right=-5), 0, 13)
        self.assertEqual(compare(a, a)[:3], (2, 2, 1.0))
        self.assertEqual(compare(a, b)[0], 0)
        self.assertIsNone(compare(movement(self.film(), 0, 13), a))


if __name__ == "__main__":
    unittest.main()
