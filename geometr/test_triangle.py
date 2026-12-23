import unittest
from triangle import area, perimeter

class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(area(3, 4), 6)

    def test_area_zero(self):
        self.assertEqual(area(3, 0), 0)

    def test_perimeter(self):
        self.assertEqual(perimeter(3, 4, 5), 12)

    def test_perimeter_equal(self):
        self.assertEqual(perimeter(5, 5, 5), 15)