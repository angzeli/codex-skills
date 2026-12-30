"""Exercise both runtime pins in a disposable repository."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from check_release_integrity import IntegrityError, sha256_bytes, validate_runtime


def pin(data):
    return sha256_bytes(f"{sha256_bytes(data)}  SKILL.md\n".encode())


class ReleaseIntegrity(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.entry = self.root / "skills/demo/SKILL.md"
        self.entry.parent.mkdir(parents=True)
        self.entry.write_bytes(b"release")
        self.files = [{"path": "skills/demo/SKILL.md", "sha256": sha256_bytes(b"release"), "bytes": 7}]
        self.manifest = self.root / "manifest.json"
        self.manifest.write_text(json.dumps(self.files))
        self.git("init", "-q")
        self.git("add", "--", "skills/demo/SKILL.md", "manifest.json")
        self.commit = self.git(
            "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit-tree", self.git("write-tree"), "-m", "Synthetic release",
        )
        self.entry.write_bytes(b"development")

    def check_runtime(self, release=None, current=None):
        return validate_runtime(
            self.root, "skills/demo", self.files, pin(b"release"), self.manifest, release, current
        )

    def test_separate_pins_preserve_strict_default(self):
        self.check_runtime(self.commit, pin(b"development"))
        with self.assertRaisesRegex(IntegrityError, "SHA-256 mismatch"):
            self.check_runtime()
        self.entry.write_bytes(b"release")
        self.check_runtime()

    def test_release_requires_current_pin(self):
        with self.assertRaisesRegex(IntegrityError, "used together"):
            self.check_runtime(self.commit)

    def test_reject_unexpected_current_bytes(self):
        self.entry.write_bytes(b"unreviewed")
        with self.assertRaisesRegex(IntegrityError, "current runtime SHA-256 mismatch"):
            self.check_runtime(self.commit, pin(b"development"))

    def test_reject_changed_historical_evidence(self):
        self.manifest.write_text("[]")
        with self.assertRaisesRegex(IntegrityError, "manifest differs"):
            self.check_runtime(self.commit, pin(b"development"))

    def test_reject_extra_tracked_runtime_file(self):
        (self.entry.parent / "extra").write_bytes(b"extra")
        self.git("add", "--", "skills/demo/extra")
        with self.assertRaisesRegex(IntegrityError, "file set"):
            self.check_runtime(self.commit, pin(b"development"))
