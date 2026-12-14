import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class EntryLineTests(unittest.TestCase):
    def test_line_within_word_and_char_limits(self):
        self.assertLessEqual(len(main.LINE.split()), 25)
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 200)

    def test_line_is_single_sentence_battery_voice(self):
        self.assertNotIn("\n", main.LINE)
        self.assertIn("3%", main.LINE)
        self.assertTrue(main.LINE.endswith("."))

    def test_validate_line_rejects_gate_breakers(self):
        self.assertEqual(main.validate_line(main.LINE), main.LINE)
        for bad in ("", "  padded  ", "two\nlines at 3%", "no charge mentioned",
                    " ".join(["word"] * 26) + " 3%", "3% " + "x" * 200):
            with self.assertRaises(ValueError):
                main.validate_line(bad)

    def test_write_entry_creates_exact_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.LINE + "\n")

    def test_program_is_deterministic(self):
        here = os.path.dirname(os.path.abspath(__file__))
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                env = dict(os.environ, OUTPUT_DIR=tmp)
                subprocess.run(
                    [sys.executable, "-P", "-s", os.path.join(here, "main.py")],
                    check=True,
                    env=env,
                    capture_output=True,
                    text=True,
                )
                with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                    outputs.append(fh.read())
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0], main.LINE + "\n")


if __name__ == "__main__":
    unittest.main()
