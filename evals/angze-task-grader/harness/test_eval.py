"""Offline regression tests for model-backed evaluation controls."""
import json
from pathlib import Path
import subprocess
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


class RoutingEvidence(unittest.TestCase):
    work = Path("/synthetic fixture")
    header = (harness.SKILL_SOURCE / "SKILL.md").read_text()[:1024]
    finished = '{"type":"turn.completed"}'
    no_read = '{"type":"item.completed","item":{"type":"agent_message","text":"Done"}}'

    def stream(self, command, output=header, status="completed", code=0):
        item = dict(type="command_execution", command=command, aggregated_output=output,
                    status=status, exit_code=code)
        return json.dumps(dict(type="item.completed", item=item)) + "\n" + self.finished

    def observe(self, stream):
        evidence = harness.parse_event_evidence(stream, self.work)
        return harness.routing_observation(dict(event_evidence=evidence, timed_out=False, exit_status=0))[0]

    def test_completed_observations(self):
        path = harness.SKILL_FILE
        for cmd in (f"cat {path}", f"/bin/zsh -lc 'head -n 20 ./{path}'",
                    f"sed -n '1,120p' '{self.work / path}'"):
            with self.subTest(cmd=cmd):
                self.assertIs(self.observe(self.stream(cmd)), True)
        self.assertIs(self.observe(self.no_read + "\n" + self.finished), False)

    def test_unverified_commands_and_incomplete_streams(self):
        path = harness.SKILL_FILE
        for stream in ("", self.no_read, "invalid\n" + self.finished,
                       self.stream(f"cat {path}", output=""),
                       self.stream(f"cat {path}", status="failed", code=1),
                       self.stream(f"test -f {path}"), self.stream(f"cat /home/demo/{path}"),
                       self.stream(f"cat other && echo {path}")):
            with self.subTest(stream=stream[:100]):
                self.assertIsNone(self.observe(stream))

    def test_inconclusive_runs_are_unscored(self):
        ids = ["R-POS-01", "R-NEG-01", "R-NEG-02"]
        args = harness.parser().parse_args(["route", *[arg for case in ids for arg in ("--case", case)]])
        responses = [
            subprocess.CompletedProcess([], 0, self.stream(f"test -f {harness.SKILL_FILE}", "", "failed", 1), ""),
            subprocess.CompletedProcess([], 9, self.no_read + "\n" + self.finished, ""),
            subprocess.TimeoutExpired([], 1, output=b"partial", stderr=b"timeout"),
        ]
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(harness, "RESULTS_ROOT", Path(tmp)), \
                patch.object(harness, "init_disposable_repo"), \
                patch.object(harness, "codex_version", return_value="stub"), \
                patch.object(harness, "run", side_effect=responses):
            self.assertEqual(harness.route_cases(args), 1)
            report = harness.load_json(next(Path(tmp).glob("routing-*/summary.json")))
        summary = report["summary"]
        self.assertEqual(summary["inconclusive"], ids)
        self.assertEqual(summary["observed_correct"], 0)
        self.assertEqual(summary["false_positives"] + summary["false_negatives"], [])
        for result in report["results"]:
            self.assertIsNone(result["observed_triggered"])
            self.assertIsNone(result["outcome_correct"])
