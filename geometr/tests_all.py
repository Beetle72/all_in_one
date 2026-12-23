import unittest
import math
import square
import circle
import rectangular_parallelepiped
import triangle


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(3), 9)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_float(self):
        self.assertEqual(square.area(2.5), 6.25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(3), 12)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_float(self):
        self.assertEqual(square.perimeter(2.5), 10)


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), 9 * math.pi)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(2.5), 6.25 * math.pi)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 6 * math.pi)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_float(self):
        self.assertAlmostEqual(circle.perimeter(2.5), 5 * math.pi)


class ParallelepipedTestCase(unittest.TestCase):
    def test_volume(self):
        self.assertEqual(
            rectangular_parallelepiped.voloume(2, 3, 4), 24)

    def test_volume_zero(self):
        self.assertEqual(
            rectangular_parallelepiped.voloume(2, 3, 0), 0)

    def test_volume_float(self):
        self.assertEqual(
            rectangular_parallelepiped.voloume(1.5, 2, 3), 9)

    def test_surface_area(self):
        self.assertEqual(
            rectangular_parallelepiped.surface_area(2, 3, 4), 52)

    def test_surface_area_cube(self):
        self.assertEqual(
            rectangular_parallelepiped.surface_area(2, 2, 2), 24)

    def test_surface_area_float(self):
        self.assertEqual(
            rectangular_parallelepiped.surface_area(1.5, 2, 3), 27)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(triangle.area(3, 4), 6)

    def test_area_zero(self):
        self.assertEqual(triangle.area(3, 0), 0)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equal(self):
        self.assertEqual(triangle.perimeter(5, 5, 5), 15)