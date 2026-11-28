#!/usr/bin/env python3
"""Test suite for one-word-ex. Pure stdlib unittest; run with:

    python3 -m unittest discover -s tests -v

from the repo root, or: python3 tests/test_main.py
"""

import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main as entry


class TestValidate(unittest.TestCase):
    def test_winning_word_valid(self):
        self.assertEqual(entry.validate("Placeholder"), "Placeholder")

    def test_single_short_word_valid(self):
        self.assertEqual(entry.validate("a"), "a")

    def test_24_chars_valid(self):
        self.assertEqual(entry.validate("x" * 24), "x" * 24)

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            entry.validate("")

    def test_whitespace_only_rejected(self):
        for bad in (" ", "   ", "\t", "\n", " \t\n "):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate(bad)

    def test_two_words_rejected(self):
        with self.assertRaises(ValueError):
            entry.validate("two words")

    def test_word_with_space_rejected(self):
        for bad in ("hello world", "Placeholder ", " Placeholder", "a b"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate(bad)

    def test_tab_and_newline_inside_rejected(self):
        for bad in ("a\tb", "a\nb", "a\rb"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate(bad)

    def test_25_chars_rejected(self):
        with self.assertRaises(ValueError):
            entry.validate("x" * 25)

    def test_100_chars_rejected(self):
        with self.assertRaises(ValueError):
            entry.validate("x" * 100)

    def test_non_string_rejected(self):
        for bad in (None, 42, b"Placeholder", ["Placeholder"]):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate(bad)

    def test_punctuation_only_rejected(self):
        for bad in ("!!!", "...", "---", "?!"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate(bad)

    def test_digits_only_rejected(self):
        for bad in ("123", "007", "1234567890"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate(bad)

    def test_mixed_punctuation_digits_rejected(self):
        for bad in ("123!", "!!!123", "12-34"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate(bad)

    def test_word_with_digits_and_letters_valid(self):
        # A real word may contain digits (e.g. leetspeak-style), as long as
        # it has letters and is a single word; the gate allows it.
        self.assertEqual(entry.validate("abc123"), "abc123")

    def test_unicode_word_valid(self):
        self.assertEqual(entry.validate("café"), "café")


class TestMainRun(unittest.TestCase):
    def test_main_writes_exact_word_no_newline(self):
        code = entry.main()
        self.assertEqual(code, 0)
        with open("/output/entry.txt", "rb") as f:
            raw = f.read()
        self.assertEqual(raw, b"Placeholder")
        self.assertFalse(raw.endswith(b"\n"))

    def test_main_is_deterministic(self):
        subprocess.run(
            [sys.executable, "main.py"], check=True, cwd=os.path.dirname(
                os.path.dirname(os.path.abspath(__file__)))
        )
        with open("/output/entry.txt", "rb") as f:
            first = f.read()
        subprocess.run(
            [sys.executable, "main.py"], check=True, cwd=os.path.dirname(
                os.path.dirname(os.path.abspath(__file__)))
        )
        with open("/output/entry.txt", "rb") as f:
            second = f.read()
        self.assertEqual(first, second)
        self.assertEqual(first, b"Placeholder")


if __name__ == "__main__":
    unittest.main(verbosity=2)
