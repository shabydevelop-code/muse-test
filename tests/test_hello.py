import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from hello import greet


class GreetTests(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("רונן"), "שלום, רונן!")

    def test_greet_with_blank_name(self):
        self.assertEqual(greet("  "), "שלום, חבר!")


if __name__ == "__main__":
    unittest.main()
