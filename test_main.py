import tempfile
import unittest
from pathlib import Path

from main import LINE, validate, write_entry


class GateTests(unittest.TestCase):
    def test_single_nonempty_line_within_140(self):
        self.assertTrue(1 <= len(LINE) <= 140)
        self.assertTrue(LINE.strip())
        self.assertNotIn("\n", LINE)
        self.assertNotIn("\r", LINE)

    def test_validate_rejects_gate_breakers(self):
        for bad in ("", "   ", "two\nlines", "x" * 141):
            with self.assertRaises(ValueError):
                validate(bad)
        self.assertEqual(validate(LINE), LINE)


class ExcuseTests(unittest.TestCase):
    def test_sendable_opening_and_twist_ending(self):
        self.assertTrue(LINE.startswith("Sorry I'm late"))
        self.assertTrue(LINE.endswith("two biscuits."))
        # The twist must come after the setup, not before it.
        self.assertLess(LINE.index("hostage"), LINE.index("ransom"))

    def test_write_entry_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            returned = write_entry(target)
            self.assertEqual(returned, target)
            self.assertEqual(target.read_text(encoding="utf-8"), LINE)


if __name__ == "__main__":
    unittest.main()
