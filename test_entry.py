import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_length(self):
        self.assertLessEqual(len(ENTRY), 200)
        self.assertGreater(len(ENTRY), 0)

    def test_single_sentence_single_line(self):
        self.assertNotIn("\n", ENTRY)
        self.assertNotIn("\r", ENTRY)
        # Exactly one sentence-ending punctuation mark, at the end.
        self.assertEqual(len(re.findall(r"[.!?]", ENTRY)), 1)
        self.assertTrue(ENTRY.endswith("."))

    def test_no_padding(self):
        self.assertEqual(ENTRY, ENTRY.strip())
        self.assertNotIn("  ", ENTRY)

    def test_no_links_or_handles(self):
        self.assertNotIn("http", ENTRY)
        self.assertNotIn("@", ENTRY)
        self.assertNotIn("#", ENTRY)

    def test_run_writes_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, str(Path(__file__).with_name("main.py"))],
                check=True,
                env=env,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, ENTRY + "\n")
            self.assertEqual(len(written.rstrip("\n").splitlines()), 1)
            self.assertLessEqual(len(written.rstrip("\n")), 200)


if __name__ == "__main__":
    unittest.main()
