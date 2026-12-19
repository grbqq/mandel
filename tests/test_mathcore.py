"""mathcore.py testleri."""

import unittest

from mandel.mathcore import color_for, escape_time, hsv_to_rgb


class EscapeTimeTests(unittest.TestCase):
    def test_origin_is_inside(self):
        self.assertEqual(escape_time(0j, max_iter=50), 50)

    def test_minus_one_is_inside(self):
        self.assertEqual(escape_time(-1 + 0j, max_iter=50), 50)

    def test_far_point_escapes_immediately(self):
        iterations = escape_time(2 + 0j, max_iter=50)
        self.assertLess(iterations, 5)

    def test_complex_point_escapes(self):
        iterations = escape_time(1 + 1j, max_iter=50)
        self.assertLess(iterations, 50)

    def test_max_iter_controls_upper_bound(self):
        self.assertEqual(escape_time(0j, max_iter=7), 7)

    def test_invalid_max_iter(self):
        with self.assertRaises(ValueError):
            escape_time(0j, max_iter=0)


class ColorTests(unittest.TestCase):
    def test_primary_hues(self):
        self.assertEqual(hsv_to_rgb(0, 1, 1), (255, 0, 0))
        self.assertEqual(hsv_to_rgb(120, 1, 1), (0, 255, 0))
        self.assertEqual(hsv_to_rgb(240, 1, 1), (0, 0, 255))

    def test_white_and_black(self):
        self.assertEqual(hsv_to_rgb(0, 0, 1), (255, 255, 255))
        self.assertEqual(hsv_to_rgb(0, 0, 0), (0, 0, 0))

    def test_inside_is_black(self):
        self.assertEqual(color_for(100, 100), (0, 0, 0))

    def test_palettes_differ(self):
        self.assertNotEqual(color_for(30, 100, "fire"), color_for(30, 100, "ocean"))

    def test_gray_is_gray(self):
        r, g, b = color_for(50, 100, "gray")
        self.assertEqual(r, g)
        self.assertEqual(g, b)


if __name__ == "__main__":
    unittest.main()
