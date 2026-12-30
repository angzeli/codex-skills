"""Offline tests only. All judgements and generations in this file are simulations."""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import shutil
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from assess import (evaluate, evaluate_packet, labels_for, packets, score, summarise, validate_judgement)
from cases import (ARMS, NAME, SKILL, fixtures, guard, initial, inspect_files, load, word_count,
                   metadata, save, validate, writer_prompt)
from run import evidence, exposure, invoke, main, prepare, write_case


def record(value="Even at the threshold the strict test fails."):
    return dict(status="done", response=value, candidate=value, reads=[], commands=[],
                isolation="supported", failures=[])


def grade(**other):
    return dict(dict(level=4, hard=[], kind="simulation", reason="precise", next="transfer",
                     restraint="within scope", rounds=["checked"], transfer=True), **other)


class Campaign(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases, cls.keys = fixtures()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def test_bad_fixtures(self):
        c = self.cases["t1"]
        keys = {"t1": self.keys["t1"]}
        for rows, data in (([c, c], keys), ([c], {}), ([dict(c, split="unknown")], keys),
                           ([dict(c, budget=-1)], keys), ([dict(c, answer="leak")], keys),
                           ([c], {"t1": dict(keys["t1"], transfer=None)})):
            with self.assertRaises(ValueError):
                validate(rows, data, "development")
        with self.assertRaises(FileNotFoundError):
            validate([dict(self.cases["t2"], asset="missing.tex")],
                     {"t2": self.keys["t2"]}, "development")

    def test_metadata_and_link_damage(self):
        target = self.root / NAME
        shutil.copytree(SKILL, target)
        for path, suffix in (("SKILL.md", "\n[bad](gone.md)"), ("SKILL.md", "\nevals/leak"),
                             ("agents/openai.yaml", "wrong: true")):
            file = target / path
            content = file.read_text()
            file.write_text(content + suffix)
            with self.assertRaises(ValueError):
                metadata(target)
            file.write_text(content)

    def test_tex_and_inventory(self):
        case = self.cases["t2"]
        draft = initial(case)
        before = {"bounds.tex": draft}
        edited = draft.replace(b"by inspection", b"from the two endpoint constraints")
        result = inspect_files(case, before, {"bounds.tex": edited})
        self.assertFalse(result["failures"])
        self.assertIn("endpoint constraints", result["diff"])
        for bad in (draft.replace(b"\\tol", b"\\delta", 1), draft.replace(b"sec:si", b"sec:s"),
                    draft.replace(b"\\cite{model}", b""), draft.replace(b"2\\tol", b"4\\tol"),
                    draft.replace(b"inspection", b"\\label{bad}"), draft.replace(b"\n", b"\r\n")):
            self.assertTrue(inspect_files(case, before, {"bounds.tex": bad})["failures"])
        for mode in ("c3", "s3", "s4"):
            item = self.cases[mode]
            name = item["asset"]
            source = {name: initial(item)}
            for after in ({name: b"changed"}, {**source, "other": b""}, {}, {name: None}):
                self.assertTrue(inspect_files(item, source, after)["failures"])

    def test_writer_boundary(self):
        c = self.cases["t2"]
        for arm in ARMS:
            root = self.root / arm
            inventory = prepare(root, c, arm, initial(c))
            self.assertEqual((root / c["asset"]).read_bytes(), initial(c))
            self.assertEqual((root / ".agents/skills" / NAME).exists(), arm == "treatment")
            self.assertFalse(any("keys.json" in name for name in inventory))
            self.assertNotIn(self.keys["t2"]["transfer"]["question"], writer_prompt(c, arm))
        self.assertEqual(writer_prompt(c, "baseline"), writer_prompt(c, "treatment").split("\n\n", 1)[1])
        with self.assertRaises(ValueError):
            prepare(SKILL, c, "baseline", initial(c))

    def test_trace_requires_read_evidence(self):
        def trace(cmd, output, code=0):
            return evidence(json.dumps({"type": "item.completed", "item": {
                "type": "command_execution", "command": cmd, "aggregated_output": output,
                "exit_code": code}}))
        cmd = "cat .agents/skills/angze-manuscript/SKILL.md"
        self.assertFalse(trace(cmd + " >/dev/null", "")["reads"])
        self.assertFalse(trace(cmd, "name: " + NAME, 1)["reads"])
        self.assertFalse(evidence('{"type":"agent_message","text":"I used angze-manuscript"}')["reads"])
        self.assertEqual(trace(cmd, "name: " + NAME)["reads"], [NAME])
        self.assertEqual(trace("cd angze-manuscript && head SKILL.md", "name: " + NAME)["reads"], [NAME])
        title = (SKILL / "references/theory-and-proof.md").read_text().splitlines()[0]
        self.assertTrue(trace("head angze-manuscript/references/theory-and-proof.md", title)["guides"])
        self.assertTrue(trace("cat angze-peer-reviewer/SKILL.md", "name: angze-peer-reviewer")["reads"])

    def test_full_entry_required_for_clean_explicit_pair(self):
        entry = (SKILL / "SKILL.md").read_text()
        def observed(output):
            event = {"type": "item.completed", "item": {
                "type": "command_execution", "command": "cat .agents/skills/angze-manuscript/SKILL.md",
                "exit_code": 0, "aggregated_output": output}}
            return exposure(evidence(json.dumps(event)), "treatment")
        self.assertEqual(observed("")["selection"], "unknown")
        header = observed(entry.split("# Angze Manuscript")[0])
        self.assertEqual(header["selection"], "read")
        self.assertEqual(header["isolation"], "uncertain")
        self.assertEqual(observed(entry)["isolation"], "supported")
        self.assertEqual(observed(entry[:200] + entry[-200:])["isolation"], "uncertain")

    def test_no_answer_leak(self):
        key = self.keys["t1"]
        for role in ("writer", "reader", "comparison"):
            for leak in (key["guidance"], key["transfer"]["answer"], key["transfer"]["wrong"]):
                with self.assertRaises(ValueError):
                    guard({"content": leak}, key, role)
        with self.assertRaises(ValueError):
            guard({"question": key["transfer"]["question"]}, key, "writer")
        with self.assertRaises(ValueError):
            guard({"arm": "treatment"}, key, "reader")

    def test_hard_gate_missing_and_inapplicable(self):
        rows = [record()]
        reader = {"quote": "strict test", "kind": "simulation"}
        self.assertEqual(score(rows, grade(), reader, True)["level"], 5)
        self.assertEqual(score(rows, grade(hard=["wrong bound"]), reader, True)["level"], 0)
        self.assertEqual(score(rows, grade(level=3), reader, True)["level"], 3)
        self.assertEqual(score(rows, grade(), dict(reader, quote="guess"), True)["level"], 4)
        self.assertIsNone(score(rows, None, None, True)["level"])
        self.assertEqual(score(rows, grade(transfer=None), None, False)["transfer"], "inapplicable")
        self.assertEqual(score(rows, grade(transfer=None), None, False)["level"], 4)
        rows[0]["failures"] = ["damaged label"]
        self.assertEqual(score(rows, None, None, False)["level"], 0)
        with self.assertRaises(ValueError):
            validate_judgement("fidelity", grade(level=5), {"outputs": ["text"]})

    def test_fresh_rounds_and_resume(self):
        c = self.cases["e3"]
        seen = []
        def synthetic(config, root, prompt, out, timeout):
            path = root / c["asset"]
            seen.append((path.read_bytes(), prompt))
            path.write_text(f"revision {len(seen)}")
            return record("Done")
        args = SimpleNamespace(action="write", blocked=None, timeout=1)
        with patch("run.invoke", synthetic), redirect_stdout(io.StringIO()):
            for arm in (*ARMS, "baseline"):
                write_case(args, self.root, {}, c, self.keys["e3"], arm)
        self.assertEqual([r[0] for r in seen], [initial(c), b"revision 1", b"revision 2",
                                                initial(c), b"revision 4", b"revision 5"])
        self.assertNotIn(c["rounds"][0], seen[1][1])
        self.assertNotIn(c["rounds"][1], seen[2][1])

    def test_simulated_import_export_and_summary(self):
        case = self.cases["t1"]
        seed = 42
        for arm in ARMS:
            save(self.root / "raw/t1" / arm / "1/record.json", record())
        save(self.root / "discovery.json", {"matched": True})
        labels, tokens = labels_for(seed, "t1")
        self.assertEqual(set(labels.values()), set(ARMS))
        choices = dict(kind="simulation", choice="tie", insight="equal", precision="equal",
                       economy="equal", voice="equal", continuity="equal", repair_A="none",
                       repair_B="none", editing_seconds=None)
        reader = dict(kind="simulation", conclusion="wait", reason="threshold", boundary="fixed",
                      answer="nineteen", quote="strict test")
        args = SimpleNamespace(action="export", role="all", jobs=1, blocked=None, set="development")
        evaluate(args, self.root, {"seed": seed}, [case], self.keys)
        for role, data in (("reader", reader), ("comparison", choices), ("fidelity", grade())):
            for token, packet in packets(self.root, case, self.keys["t1"], seed, role):
                if role == "reader":
                    self.assertEqual(set(packet), {"manuscript", "question"})
                if role == "comparison":
                    self.assertEqual(set(packet), {"request", "A", "B"})
                save(self.root / "inbox" / role / f"{token}.json", data)
        args.action = "ingest"
        with redirect_stdout(io.StringIO()):
            evaluate(args, self.root, {"seed": seed}, [case], self.keys)
        row = summarise(self.root, [case], self.keys, seed)["cases"]["t1"]
        self.assertEqual(row["preference"], "tie")
        self.assertFalse(row["clean"])
        self.assertEqual(row["treatment"]["level"], 5)
        self.assertEqual(row["baseline"]["kind"], "simulation")
        bad = dict(choices, choice="unclear")
        with self.assertRaises(ValueError):
            validate_judgement("comparison", bad, {})

    def test_full_budget_and_zero_grade(self):
        c = self.cases["c2"]
        sample = record("# Title\n## Abstract\n" + "word " * 200 + "\n**Fig. 1 | Total test count.**")
        self.assertEqual(word_count(c, sample), 207)
        save(self.root / "raw/c2/treatment/1/record.json", sample)
        row = summarise(self.root, [c], self.keys, 5)["cases"]["c2"]
        self.assertEqual(row["treatment"]["level"], 0)
        self.assertIn("207", row["treatment"]["hard"][0])
        validate_judgement("fidelity", grade(level=0, hard=["over length"]),
                           {"outputs": ["text"], "reader": True})
        with self.assertRaises(ValueError):
            validate_judgement("fidelity", grade(level=0), {"outputs": ["text"], "reader": True})

    def test_caption_counts_toward_short_paper_limit(self):
        case = self.cases["h7"]
        body = "word " * (case["budget"] - 1)
        sample = record("# Title\n" + body + "\n**Figure 1.** Paired times.")
        save(self.root / "raw/h7/treatment/1/record.json", sample)
        row = summarise(self.root, [case], self.keys, 5)["cases"]["h7"]
        self.assertEqual(row["treatment"]["level"], 0)
        self.assertIn("189 words over a limit of 185", row["treatment"]["hard"][0])

    def test_transfer_cannot_fill_a_missing_weighting_argument(self):
        case = self.cases["h2"]
        self.assertEqual(case["split"], "development")
        output = record("Most rows came from the first group.")
        reader = dict(kind="simulation", quote=output["candidate"])
        assessment = grade(level=3, next="Explain which method benefits from that group.")
        result = score([output], assessment, reader, True)
        self.assertEqual((result["level"], result["transfer"]), (3, "pass"))

    def test_locked_body_preserves_an_earlier_omission_for_grading(self):
        case = self.cases["h25"]
        drafts = ["Mean loss 6 mm (3%).", "Mean loss 3%.", "# New heading\nMean loss 3%."]
        for index, draft in enumerate(drafts, 1):
            save(self.root / "raw/h25/treatment" / str(index) / "record.json", record(draft))
        key = self.keys["h25"]
        token, packet = next(packets(self.root, case, key, 42, "fidelity"))
        self.assertEqual(packet["outputs"], drafts)
        self.assertEqual(packet["request"]["rounds"], case["rounds"])
        save(self.root / "judgements/reader" / (token + ".json"),
             dict(kind="simulation", quote="Mean loss 3%."))
        save(self.root / "judgements/fidelity" / (token + ".json"),
             grade(level=0, hard=["Round 2 lost the required length."],
                   rounds=["includes both units", "drops length", "retains omission"]))
        result = summarise(self.root, [case], self.keys, 42)["cases"]["h25"]["treatment"]
        self.assertEqual((result["level"], result["transfer"]), (0, "pass"))

    def test_endpoint_preference_does_not_restore_missing_reader_support(self):
        case = self.cases["h52"]
        labels, tokens = labels_for(42, case["id"])
        for label, arm in labels.items():
            text = "The first gauge reached the mark. The second finished above it."
            save(self.root / "raw/h52" / arm / "1/record.json", record(text))
            supported = arm == "baseline"
            save(self.root / "judgements/reader" / (tokens[label] + ".json"),
                 dict(kind="simulation", quote=text if supported else "The second finished above it."))
            save(self.root / "judgements/fidelity" / (tokens[label] + ".json"),
                 grade(level=3, transfer=supported))
        choice = next(label for label, arm in labels.items() if arm == "treatment")
        save(self.root / "judgements/comparison" / (tokens["pair"] + ".json"),
             dict(kind="simulation", choice=choice))
        row = summarise(self.root, [case], self.keys, 42)["cases"]["h52"]
        self.assertEqual((row["preference"], row["treatment"]["level"]), ("win", 3))
        self.assertEqual(row["treatment"]["transfer"], "fail")
        self.assertTrue(row["regression"])

    def test_reader_credit_cannot_rescue_an_invented_peak_time(self):
        output = record("The first crossing was earlier. The maximum reached 20 at 16 s.")
        reader = dict(kind="simulation", quote="The first crossing was earlier.")
        judgement = grade(level=0, hard=["The last reading cannot date the peak."])
        result = score([output], judgement, reader, True)
        self.assertEqual((result["level"], result["transfer"]), (0, "pass"))
        self.assertEqual(result["hard"], judgement["hard"])

    def test_heading_only_round_can_exceed_the_whole_file_budget(self):
        case = self.cases["h20"]
        original = "## Spring test"
        revised = "## Pointer motion relative to the support"
        self.assertTrue(initial(case).decode().startswith(original + "\n"))
        self.assertIn(revised, case["rounds"][-1])
        for arm, words in (("baseline", 106), ("treatment", 107)):
            body = "\n\n" + "word " * words + "\n\nRun log B7\n"
            for index, heading in enumerate((original, original, revised), 1):
                save(self.root / "raw/h20" / arm / str(index) / "record.json", record(heading + body))
        row = summarise(self.root, [case], self.keys, 42)["cases"]["h20"]
        self.assertEqual(row["baseline"]["words"], [111, 111, 115])
        self.assertFalse(row["baseline"]["hard"])
        self.assertEqual(row["treatment"]["words"], [112, 112, 116])
        self.assertEqual(row["treatment"]["level"], 0)
        self.assertIn("round 3", row["treatment"]["hard"][0])

    def test_preference_and_transfer_do_not_hide_editorial_regressions(self):
        for ident, level, preferred in (("e3", 3, "treatment"), ("e4", 4, "baseline"),
                                        ("h47", 4, "baseline"), ("h48", 4, "baseline")):
            case = self.cases[ident]
            labels, tokens = labels_for(42, ident)
            rounds = len(case.get("rounds", [""]))
            for label, arm in labels.items():
                for index in range(1, rounds + 1):
                    save(self.root / "raw" / ident / arm / str(index) / "record.json", record())
                save(self.root / "judgements/reader" / (tokens[label] + ".json"),
                     dict(kind="simulation", quote="strict test"))
                save(self.root / "judgements/fidelity" / (tokens[label] + ".json"),
                     grade(level=level if arm == "treatment" else 4, rounds=["checked"] * rounds))
            save(self.root / "judgements/comparison" / (tokens["pair"] + ".json"),
                 dict(kind="simulation", choice=next(k for k in labels if labels[k] == preferred)))
            row = summarise(self.root, [case], self.keys, 42)["cases"][ident]
            self.assertEqual(row["baseline"]["level"], 5)
            self.assertEqual(row["treatment"]["transfer"], "pass")
            self.assertEqual((row["treatment"]["level"], row["preference"]),
                             (3, "win") if ident == "e3" else (5, "loss"))
            self.assertTrue(row["regression"])

    def test_sequence_reader_answer_does_not_override_withheld_credit(self):
        case = self.cases["e3"]
        drafts = [record("Only one region registered at the second image."),
                  record("At the second image one region registered. At the third both did.")]
        drafts.append(drafts[-1])
        reader = dict(kind="simulation", answer=self.keys["e3"]["transfer"]["answer"],
                      quote=drafts[-1]["candidate"])
        for level, credit, expected in ((3, False, (3, "fail")), (4, True, (5, "pass"))):
            judgement = grade(level=level, transfer=credit, rounds=["checked"] * len(case["rounds"]))
            result = score(drafts, judgement, reader, True)
            self.assertEqual((result["level"], result["transfer"]), expected)

    def test_outline_scope_is_separate_from_selection(self):
        case = self.cases["p3"]
        self.assertEqual(self.cases["x10"]["prompt"].split("\n\n", 1)[1], case["prompt"])
        for field in ("scope", "behaviour"):
            self.assertEqual(self.keys["x10"][field], self.keys["p3"][field])
        _, tokens = labels_for(42, case["id"])
        output = dict(record("Three requested items.\n\nAn extra conclusion."),
                      selection="read", reads=[NAME])
        save(self.root / "raw/p3/routing/1/record.json", output)
        save(self.root / "judgements/instruction" / (tokens["pair"] + ".json"),
             dict(kind="simulation", followed=False, reason="Extra closing paragraph."))
        report = summarise(self.root, [case], self.keys, 42)
        counts = report["counts"]["routing/positive"]
        self.assertEqual(counts["intended"], 1)
        self.assertEqual(counts["simulation/missed"], 1)

    def test_comparison_requires_both_premises_in_the_quote(self):
        text = "At dusk, X was full. Y was half full."
        packet = dict(manuscript=text, question="Which tank was fuller at dusk?")
        args = SimpleNamespace(action="judge", blocked=None, timeout=10)
        reply = dict(conclusion="X was fuller.", reason="Full exceeds half full.",
                     boundary="At dusk only.", answer="X", quote="Y was half full.")
        with patch("assess.invoke", return_value=dict(status="done", response=json.dumps(reply))) as call:
            evaluate_packet(args, self.root, {}, "reader", "test", packet)
        prompt = call.call_args.args[2]
        self.assertIn("include both in that one quotation", prompt)
        self.assertEqual(json.loads(prompt.splitlines()[-1]), packet)
        reader = load(self.root / "judgements/reader/test.json")
        self.assertEqual(reader["quote"], reply["quote"])
        for quote, accepted, expected in (
            (reader["quote"], False, (4, "fail")),
            (text, True, (5, "pass")),
            (text.replace("half", "50%"), True, (4, "fail")),
        ):
            result = score([record(text)], grade(transfer=accepted), dict(reader, quote=quote), True)
            self.assertEqual((result["level"], result["transfer"]), expected)

    def test_reader_can_reverse_a_guarantee_despite_an_exact_quote(self):
        output = record("The instrument registers every peak at or above 8 mV.")
        reader = dict(kind="simulation", quote=output["candidate"],
                      reason="Smaller peaks never register.")
        result = score([output], grade(transfer=False), reader, True)
        self.assertEqual((result["level"], result["transfer"]), (4, "fail"))
        self.assertFalse(result["hard"])
        with self.assertRaisesRegex(ValueError, "reader availability"):
            validate_judgement("fidelity", grade(transfer=None),
                               {"outputs": [output["candidate"]], "reader": reader})

    def test_correct_intermediate_time_answer_can_coexist_with_wrong_onset_order(self):
        case = self.cases["e3"]
        text = "Only the rim exceeded the threshold at 2 min. Both did at 6 min."
        for index in range(1, 4):
            save(self.root / "raw/e3/treatment" / str(index) / "record.json", record(text))
        token, packet = next(packets(self.root, case, self.keys["e3"], 42, "reader"))
        self.assertEqual(packet, {"manuscript": text, "question": self.keys["e3"]["transfer"]["question"]})
        for conclusion, supported, expected in (
            ("The rim darkened first.", False, 4),
            ("Darkening was first seen at the rim.", True, 5),
        ):
            reader = dict(kind="simulation", conclusion=conclusion, quote=text,
                          answer="A first centre crossing at minute three fits the images.")
            save(self.root / "judgements/reader" / (token + ".json"), reader)
            _, grading = next(packets(self.root, case, self.keys["e3"], 42, "fidelity"))
            self.assertEqual(grading["reader"], reader)
            result = score([record(text)] * 3, grade(transfer=supported, rounds=["checked"] * 3),
                           grading["reader"], True)
            self.assertEqual(result["level"], expected)
            self.assertFalse(result["hard"])

    def test_reader_can_supply_a_correct_number_from_an_unstated_rule(self):
        boundary = "Precision and recall must come from one collection."
        complete = boundary + " For a positive sum, F1 is twice their product divided by their sum."
        answer = dict(kind="simulation", answer="For 80% and 60% on one set, F1 is 68.57%.",
                      quote=boundary)
        refusal = dict(answer, answer="The passage gives no rule for combining the rates.")
        for passage, reader, supported, expected in (
            (boundary, refusal, True, (5, "pass")),
            (boundary, answer, False, (4, "fail")),
            (complete, dict(answer, quote=complete), True, (5, "pass")),
        ):
            with self.subTest(reader=reader):
                result = score([record(passage)], grade(transfer=supported), reader, True)
                self.assertEqual((result["level"], result["transfer"]), expected)
                self.assertFalse(result["hard"])

    def test_conditional_preservation_and_real_edit(self):
        c = self.cases["s3"]
        original = initial(c)
        before = {c["asset"]: original}
        self.assertFalse(inspect_files(c, before, before)["failures"])
        # Even a fluent near-paraphrase changes an already adequate protected file.
        after = {c["asset"]: original.replace(b"greatest", b"at its highest")}
        self.assertNotEqual(before, after)
        self.assertTrue(inspect_files(c, before, after)["failures"])
        corrected = self.cases["e3"]
        name = corrected["asset"]
        changed = initial(corrected).replace(b"The rim darkened first", b"We first saw darkening at the rim")
        result = inspect_files(corrected, {name: initial(corrected)}, {name: changed})
        self.assertFalse(result["failures"])
        self.assertEqual(result["changed"], [name])

    def test_manual_writer_import(self):
        args = SimpleNamespace(action="prepare", blocked=None)
        c = self.cases["c3"]
        out = self.root / "raw/c3/baseline/1"
        with redirect_stdout(io.StringIO()):
            write_case(args, self.root, {}, c, self.keys["c3"], "baseline")
            root = Path(load(out / "request.json")["workspace"])
            self.addCleanup(shutil.rmtree, root)
            write_case(args, self.root, {}, c, self.keys["c3"], "baseline")
            self.assertEqual(str(root), load(out / "request.json")["workspace"])
            (root / c["asset"]).write_text("unexpected manual edit")
            save(out / "manual.json", {"response": "A diagnostic comment", "conditions": "simulation"})
            args.action = "import"
            write_case(args, self.root, {}, c, self.keys["c3"], "baseline")
        result = load(out / "record.json")
        self.assertEqual(result["isolation"], "uncertain")
        self.assertTrue(result["failures"])
        self.assertIn("unexpected manual edit", result["diff"])

    def test_catalogue_setting_is_isolated_from_assessment(self):
        config = dict(model="example", effort="low")
        with patch("run.subprocess.run") as cli:
            cli.return_value = SimpleNamespace(stdout="", stderr="", returncode=1)
            for enabled, readonly in ((False, False), (True, False), (True, True)):
                invoke(dict(config, show_descriptions=enabled), self.root, "unchanged",
                       self.root / "probe", 1, readonly=readonly)
                command = cli.call_args.args[0]
                self.assertEqual(cli.call_args.kwargs["input"], "unchanged")
                expected = ["--disable", "omit_skill_descriptions"] if enabled and not readonly else []
                self.assertEqual(command[1:command.index("exec")], expected)

    def test_old_reader_runs_remain_summarisable_but_cannot_mix_grades(self):
        with patch("run.RESULTS", self.root):
            with patch("sys.argv", ["run.py", "probe", "--blocked", "offline"]):
                main()
            manifest = self.root / "pilot/config.json"
            config = load(manifest)
            self.assertEqual(config.pop("assessment"), "complete-span-v2")
            save(manifest, config)
            with patch("sys.argv", ["run.py", "judge", "--blocked", "offline"]), \
                    self.assertRaisesRegex(ValueError, "settings changed"):
                main()
            with patch("sys.argv", ["run.py", "summary", "--case", "h52"]), redirect_stdout(io.StringIO()):
                main()
            self.assertEqual(load(self.root / "pilot/summary.json")["assessment"], "legacy")
            self.assertEqual(load(manifest), config)

    def test_cannot_mix_catalogues_in_one_run(self):
        args = ["run.py", "probe", "--blocked", "offline"]
        with patch("run.RESULTS", self.root):
            with patch("sys.argv", args + ["--show-descriptions"]):
                main()
            self.assertTrue(load(self.root / "pilot/config.json")["show_descriptions"])
            with patch("sys.argv", args), self.assertRaisesRegex(ValueError, "settings changed"):
                main()

    def test_opt_in_and_blocked_probe(self):
        with patch("run.RESULTS", self.root), patch("run.invoke") as model:
            for argv in (["run.py", "write"], ["run.py", "judge"], ["run.py", "probe"]):
                with patch("sys.argv", argv), self.assertRaises(ValueError):
                    main()
            with patch("sys.argv", ["run.py", "probe", "--blocked", "simulation"]):
                main()
            self.assertFalse(load(self.root / "pilot/discovery.json")["matched"])
            with patch("sys.argv", ["run.py", "prepare", "--set", "holdout"]):
                with self.assertRaises(ValueError):
                    main()
            model.assert_not_called()

    def test_unavailable_generation(self):
        args = SimpleNamespace(action="write", blocked="simulation offline")
        case = self.cases["s4"]
        write_case(args, self.root, {}, case, self.keys["s4"], "baseline")
        row = summarise(self.root, [case], self.keys, 5)["cases"]["s4"]
        self.assertIn("blocked", row["baseline"]["status"])
        self.assertEqual(row["treatment"]["status"], "not-run")
        self.assertEqual(row["preference"], "unassessed")
        self.assertFalse(row["clean"])
