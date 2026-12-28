"""Tests for published-date display in generated job tables."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import update_readme  # noqa: E402


class TestPostedDate(unittest.TestCase):
    def test_formats_date_as_mm_dd_yy(self):
        self.assertEqual(update_readme.posted_date_label("2026-11-09"), "11-09-26")

    def test_table_uses_posted_header_and_source_date(self):
        job = {
            "company": "Example",
            "position": "Intern",
            "location": "Austin, TX",
            "apply_url": "https://jobs.example/123",
            "date_seen": "2026-11-09",
        }
        table = update_readme.build_table([job])
        self.assertIn("| Company | Position | Location | Posting | Details | Posted |", table)
        self.assertIn("| **Example** | Intern | Austin, TX | [Apply](https://jobs.example/123) | - | 11-09-26 |", table)


if __name__ == "__main__":
    unittest.main()
