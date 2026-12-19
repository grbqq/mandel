"""cli.py testleri."""

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from mandel import cli


class CliTests(unittest.TestCase):
    def run_cli(self, argv):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = cli.main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_ascii_mode(self):
        code, out, _ = self.run_cli(["--mode", "ascii", "--width", "30", "--height", "8", "--max-iter", "20"])
        self.assertEqual(code, 0)
        lines = out.rstrip("\n").split("\n")
        self.assertEqual(len(lines), 8)
        self.assertTrue(all(len(line) == 30 for line in lines))

    def test_ansi_mode(self):
        code, out, _ = self.run_cli(["--mode", "ansi", "--width", "10", "--height", "4", "--max-iter", "10"])
        self.assertEqual(code, 0)
        self.assertIn("\x1b[38;2;", out)

    def test_center_and_span(self):
        code, out, _ = self.run_cli(
            ["--mode", "ascii", "--center", "-0.5,0", "--span", "2", "--width", "20", "--height", "6", "--max-iter", "20"]
        )
        self.assertEqual(code, 0)
        self.assertEqual(len(out.rstrip("\n").split("\n")), 6)

    def test_invalid_center(self):
        with self.assertRaises(SystemExit) as context:
            self.run_cli(["--center", "bozuk"])
        self.assertEqual(context.exception.code, 2)

    def test_invalid_value_exit_code(self):
        code, _, err = self.run_cli(["--mode", "ascii", "--width", "0"])
        self.assertEqual(code, 2)
        self.assertIn("genişlik", err)


if __name__ == "__main__":
    unittest.main()
