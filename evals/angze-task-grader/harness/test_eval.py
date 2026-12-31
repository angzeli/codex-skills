"""Offline regression tests for model-backed evaluation controls."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import eval as harness


class BaselineIsolation(unittest.TestCase):
    def test_rejects_installed_skills_before_model_call(self):
        args = harness.parser().parse_args(["smoke-ab", "--case", "docs-typo"])
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            profile = home / "custom profile"
            with patch.dict("os.environ", HOME=tmp, CODEX_HOME=str(profile)), \
                    patch.object(harness, "init_disposable_repo"), \
                    patch.object(harness, "run_codex") as execute:
                for root in (home / ".agents", home / ".codex", profile):
                    target = root / "skills" / "angze-task-grader"
                    target.parent.mkdir(parents=True)
                    target.symlink_to(harness.SKILL_SOURCE)
                    with self.subTest(root=root), self.assertRaisesRegex(ValueError, "clean profile"):
                        harness.smoke_ab(args)
                    target.unlink()
                execute.assert_not_called()

    def test_baseline_command_disqualifies_comparison(self):
        args = harness.parser().parse_args(["smoke-ab", "--case", "docs-typo"])
        result = {"event_evidence": {"commands": ["cat /plugin/angze-task-grader/SKILL.md"]}}
        with tempfile.TemporaryDirectory() as tmp, \
                patch.dict("os.environ", HOME=tmp, CODEX_HOME=tmp), \
                patch.object(harness, "init_disposable_repo"), \
                patch.object(harness, "run_codex", return_value=result) as execute:
            with self.assertRaisesRegex(ValueError, "Discarding comparison"):
                harness.smoke_ab(args)
            execute.assert_called_once()
