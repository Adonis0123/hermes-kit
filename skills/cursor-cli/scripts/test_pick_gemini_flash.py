#!/usr/bin/env python3
"""Unit tests for pick_gemini_flash. No live cursor-agent."""
from __future__ import annotations

import unittest

from pick_gemini_flash import ids_from_list_text, pick

SAMPLE = """
You are logged in with cursor.com.

Default model: grok-4.7

Available models:
  - default
  * grok-4.7 (default)
  - composer-2.5
  - gemini-4-neon
  - gemini-3.7-flash
  - gemini-3.8-flash
  - gemini-3.6-flash
  - gemini-3.1-pro
"""

SAMPLE_WITH_39 = SAMPLE.replace("  - gemini-3.8-flash\n", "  - gemini-3.8-flash\n  - gemini-3.9-flash\n")


class PickGeminiFlashTest(unittest.TestCase):
    def test_picks_38_high_not_composer_or_medium(self):
        self.assertEqual(pick(ids_from_list_text(SAMPLE)), "gemini-3.8-flash-high")

    def test_newer_flash_wins(self):
        self.assertEqual(pick(ids_from_list_text(SAMPLE_WITH_39)), "gemini-3.9-flash-high")

    def test_ignores_below_floor(self):
        text = "  - gemini-3.7-flash\n"
        self.assertIsNone(pick(ids_from_list_text(text)))

    def test_accepts_major_only_id(self):
        text = "  - gemini-3.8-flash\n  - gemini-4-flash\n"
        self.assertEqual(pick(ids_from_list_text(text)), "gemini-4-flash-high")

    def test_empty(self):
        self.assertIsNone(pick(ids_from_list_text("  - default\n  * grok-4.7 (default)\n")))


if __name__ == "__main__":
    unittest.main()
