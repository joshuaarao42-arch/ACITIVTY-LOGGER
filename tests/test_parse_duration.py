import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

try:
    import activity_logger as app
except ImportError:  # tkinter, customtkinter or matplotlib is not installed
    app = None


@unittest.skipIf(app is None, "app dependencies are not installed")
class ParseDurationTests(unittest.TestCase):
    def test_accepted_formats(self):
        for text, minutes in (("45", 45), ("1:30", 90), ("0:59", 59), ("1h30m", 90), ("2h", 120), ("90m", 90)):
            with self.subTest(text=text):
                self.assertEqual(app.parse_duration(text), minutes)

    def test_impossible_minutes_are_rejected(self):
        for text in ("1:60", "1:75", "0:99"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                app.parse_duration(text)


if __name__ == "__main__":
    unittest.main()
