"""Tests for main.py."""

import main
import os
import tempfile
import unittest


class TestLine(unittest.TestCase):
    def test_line_length(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 280)

    def test_line_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)

    def test_write_entry_content(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertEqual(content, main.LINE + "\n")

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path1 = os.path.join(tmpdir, "a.txt")
            path2 = os.path.join(tmpdir, "b.txt")
            main.write_entry(path1)
            main.write_entry(path2)
            with open(path1, encoding="utf-8") as fa, open(path2, encoding="utf-8") as fb:
                self.assertEqual(fa.read(), fb.read())


if __name__ == "__main__":
    unittest.main()
