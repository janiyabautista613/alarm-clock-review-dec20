"""Tests for the one-line alarm clock review entry."""

import unittest

from main import LINE, MAX_CHARS


class TestLine(unittest.TestCase):
    def test_within_cap(self) -> None:
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), MAX_CHARS)

    def test_single_line(self) -> None:
        self.assertNotIn("\n", LINE)
        self.assertEqual(LINE.strip(), LINE)

    def test_is_a_review_of_this_clock(self) -> None:
        # A star rating plus this clock's own details, not mornings
        # in general: the docked star, the red glow, the 6:30 shriek.
        self.assertIn("★", LINE)
        self.assertIn("Docked one star", LINE)
        self.assertIn("6:30", LINE)
        self.assertIn("shriek", LINE)

    def test_twist_lands(self) -> None:
        self.assertIn("evacuates me", LINE)
        self.assertTrue(LINE.endswith("soul clocks in."))


if __name__ == "__main__":
    unittest.main()
