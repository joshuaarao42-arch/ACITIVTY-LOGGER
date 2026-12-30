import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

try:
    import activity_logger as app
except ImportError:  # tkinter, customtkinter or matplotlib is not installed
    app = None


@unittest.skipIf(app is None, "app dependencies are not installed")
class ClipTests(unittest.TestCase):
    def test_long_text_fits_the_column(self):
        self.assertEqual(app.clip("x" * 40, 24), "x" * 21 + "...")

    def test_text_that_fits_is_unchanged(self):
        self.assertEqual(app.clip("x" * 24, 24), "x" * 24)


if __name__ == "__main__":
    unittest.main()
