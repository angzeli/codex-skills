"""Verify the archived originals without running Matplotlib."""
import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class FrozenBaselines(unittest.TestCase):
    def test_original_pngs(self):
        for suite in (ROOT, ROOT / "resistor_colour_eval"):
            freeze = json.loads((suite / "baseline_freeze.json").read_text())
            self.assertEqual(len(freeze["output_sha256"]), 3)
            for name, digest in freeze["output_sha256"].items():
                original = suite / "frozen" / name
                with self.subTest(original=original):
                    self.assertEqual(original.resolve(), original)
                    self.assertEqual(hashlib.sha256(original.read_bytes()).hexdigest(), digest)
