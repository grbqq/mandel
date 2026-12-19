"""render.py testleri."""

import unittest

from mandel.render import ASCII_RAMP, render_ansi, render_ascii


class AsciiRenderTests(unittest.TestCase):
    def test_dimensions(self):
        lines = render_ascii(40, 10, max_iter=20)
        self.assertEqual(len(lines), 10)
        self.assertTrue(all(len(line) == 40 for line in lines))

    def test_only_ramp_characters(self):
        lines = render_ascii(20, 8, max_iter=20)
        used = set("".join(lines))
        self.assertTrue(used <= set(ASCII_RAMP))

    def test_invert_changes_output(self):
        normal = render_ascii(30, 10, max_iter=30)
        inverted = render_ascii(30, 10, max_iter=30, invert=True)
        self.assertNotEqual(normal, inverted)

    def test_center_affects_content(self):
        inside = render_ascii(20, 8, center=(0.0, 0.0), span=0.5, max_iter=30)
        outside = render_ascii(20, 8, center=(10.0, 10.0), span=0.5, max_iter=30)
        self.assertNotEqual(inside, outside)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            render_ascii(0, 10)

    def test_invalid_span(self):
        with self.assertRaises(ValueError):
            render_ascii(10, 10, span=0)


class AnsiRenderTests(unittest.TestCase):
    def test_dimensions(self):
        lines = render_ansi(16, 6, max_iter=20)
        self.assertEqual(len(lines), 6)

    def test_contains_truecolor_sequences(self):
        line = render_ansi(8, 4, max_iter=20)[0]
        self.assertIn("\x1b[38;2;", line)
        self.assertIn("▀", line)
        self.assertTrue(line.endswith("\x1b[0m"))

    def test_invalid_palette(self):
        with self.assertRaises(ValueError):
            render_ansi(8, 4, palette="neon")


if __name__ == "__main__":
    unittest.main()
