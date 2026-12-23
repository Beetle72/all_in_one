import unittest
from rectangular_parallelepiped import voloume, surface_area

class ParallelepipedTestCase(unittest.TestCase):
    def test_volume(self):
        self.assertEqual(voloume(2, 3, 4), 24)

    def test_volume_zero(self):
        self.assertEqual(voloume(2, 3, 0), 0)

    def test_volume_float(self):
        self.assertEqual(voloume(1.5, 2, 3), 9)

    def test_surface_area(self):
        self.assertEqual(surface_area(2, 3, 4), 52)

    def test_surface_area_cube(self):
        self.assertEqual(surface_area(2, 2, 2), 24)

    def test_surface_area_float(self):
        self.assertEqual(surface_area(1.5, 2, 3), 27)