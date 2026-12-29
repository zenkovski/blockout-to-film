import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cloud import numbers, price  # noqa: E402
from doctor import INSTALL, PLACES  # noqa: E402


class Cloud(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(numbers("1-4,9"), [1, 2, 3, 4, 9])
        self.assertEqual(numbers("120"), [120])

    def test_price_against_a_real_bill(self):
        """406 pictures on 5 cards: 12 minutes and $3.50. About 6.4 s for each picture."""
        dollars, minutes = price(406, 6.4, 5)
        self.assertAlmostEqual(dollars, 3.5, delta=0.6)
        self.assertLess(abs(minutes - 12), 3)

    def test_more_cards_cost_little_more(self):
        one, many = price(240, 10, 1), price(240, 10, 8)
        self.assertLess(many[0], one[0] * 1.3)
        self.assertLess(many[1], one[1] / 5)
        self.assertEqual(price(1, 10, 8), price(1, 10, 1))

    def test_every_system_has_an_answer(self):
        self.assertEqual(set(INSTALL), set(PLACES))


if __name__ == "__main__":
    unittest.main()
