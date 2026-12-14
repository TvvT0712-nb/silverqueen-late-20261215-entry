import tempfile
import unittest
from pathlib import Path

from main import LINE, write_entry


class EntryLineTests(unittest.TestCase):
    def test_gate_length_and_single_line(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 140)
        self.assertTrue(LINE.strip())
        self.assertNotIn("\n", LINE)
        LINE.encode("utf-8")

    def test_line_is_a_sendable_excuse_with_final_twist(self):
        self.assertTrue(LINE.startswith("Sorry I'm late"))
        self.assertTrue(LINE.endswith("two biscuits."))

    def test_write_entry_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            write_entry(target)
            self.assertEqual(target.read_text(encoding="utf-8"), LINE)


if __name__ == "__main__":
    unittest.main()
