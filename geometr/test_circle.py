import unittest
import math
from circle import area, perimeter

class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(area(3), 9 * math.pi)

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(area(2.5), 6.25 * math.pi)

    def test_perimeter(self):
        self.assertAlmostEqual(perimeter(3), 6 * math.pi)

    def test_perimeter_zero(self):
        self.assertEqual(perimeter(0), 0)

    def test_perimeter_float(self):
        self.assertAlmostEqual(perimeter(2.5), 5 * math.pi)