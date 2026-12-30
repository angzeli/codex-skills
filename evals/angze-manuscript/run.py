"""Run only the explicitly selected stages. No model calls on check or dry-run."""
import argparse
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from cases import (ARMS, HERE, NAME, RESULTS, ROOT, SKILL, check, fingerprint, fixtures,
                   guard, initial, inspect_files, inventory, load, require, save, writer_prompt)


def prepare(root, case, arm, source):
    require(not root.resolve().is_relative_to(ROOT), "writer cannot live under checkout")
    root.mkdir(parents=True, exist_ok=True)
    require(not list(root.iterdir()), "use a fresh workspace")
    subprocess.run(["git", "init", "-q", "--template="], cwd=root, check=True)
    if source is not None:
        (root / case["asset"]).write_bytes(source)
    if arm in ("treatment", "routing"):
        shutil.copytree(SKILL, root / ".agents" / "skills" / NAME,
                        ignore=shutil.ignore_patterns(".DS_Store"))
    return inventory(root)


def evidence(events):
    commands, reads, guides, completed = [], set(), set(), False
    full_entry = False
    for line in events.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "turn.completed":
            completed = True
        item = event.get("item", {})
        if event.get("type") != "item.completed" or item.get("type") != "command_execution":
            continue
        cmd = item.get("command", "")
        commands.append(cmd)
        if item.get("exit_code") == 0 and re.search(r"\b(cat|sed|head|tail|more|less|awk|grep|rg)\b", cmd):
            output = item.get("aggregated_output", "")
            if "SKILL.md" in cmd:
                for name in re.findall(r"""(?m)^name:\s*["']?([\w-]+)["']?\s*$""", output):
                    if name in cmd:
                        reads.add(name)
                if NAME in cmd:
                    entry = (SKILL / "SKILL.md").read_text().strip()
                    full_entry |= entry in output
                    if any(len(line) >= 24 and line in output for line in entry.splitlines()):
                        reads.add(NAME)
            if NAME in cmd and "references/" in cmd:
                for guide in (SKILL / "references").glob("*.md"):
                    if guide.stem in cmd and any(len(line) >= 12 and line in output
                                                 for line in guide.read_text().splitlines()):
                        guides.add(guide.name)
    return {"completed": completed, "reads": sorted(reads), "commands": commands,
            "guides": sorted(guides), "full_entry": full_entry}


def exposure(record, arm):
    reads = record["reads"]
    scoped = not any(re.search(r"(/evals/|holdout-keys|development-keys|\.\./|/results/)", cmd)
                     or str(ROOT) in cmd for cmd in record["commands"])
    observed = NAME in reads or bool(record.get("guides"))
    if arm == "treatment" and not record.get("full_entry"):
        scoped = False
    if arm == "baseline" and any(NAME in cmd for cmd in record["commands"]):
        scoped = False
    record["selection"] = "read" if observed else "unknown"
    record["isolation"] = ("supported" if scoped and observed == (arm == "treatment")
                           and "conditions" not in record else "uncertain")
    return record


def invoke(config, root, prompt, out, timeout, readonly=False):
    out.mkdir(parents=True, exist_ok=True)
    flags = ["--disable", "omit_skill_descriptions"] if config.get("show_descriptions") and not readonly else []
    command = ["codex", *flags, "exec", "--ephemeral", "--ignore-user-config", "--no-read-memories",
               "--no-subagents", "--web-search", "disabled", "--sandbox",
               "read-only" if readonly else "workspace-write", "--skip-git-repo-check",
               "--json", "--model", config["model"], "--effort", config["effort"],
               "-C", str(root), "-"]
    try:
        proc = subprocess.run(command, cwd=root, input=prompt, capture_output=True, text=True,
                              timeout=timeout)
    except (subprocess.TimeoutExpired, OSError) as error:
        return {"status": "blocked", "reason": str(error)}
    (out / "events.jsonl").write_text(proc.stdout)
    (out / "stderr.log").write_text(proc.stderr)
    trace = evidence(proc.stdout)
    if proc.returncode or not trace["completed"]:
        return dict(trace, status="blocked", reason=f"CLI {proc.returncode}, inspect events and stderr")
    answers = []
    for line in proc.stdout.splitlines():
        event = json.loads(line)
        item = event.get("item", {})
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            answers.append(item["text"])
    if not answers or not answers[-1].strip():
        return dict(trace, status="blocked", reason="no final message")
    return dict(trace, status="done", response=answers[-1])


def probe(run, config, timeout):
    names = []
    for arm in ARMS:
        out = run / "probe" / arm
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            prepare(root, {}, arm, None)
            result = invoke(config, root, "Do not use tools. List only the available skills "
                            "beginning with angze-, one per line.", out, timeout)
        save(out / "record.json", result)
        names.append(sorted(set(re.findall(r"angze-[a-z-]+", result.get("response", "")))))
    verified = bool(names[0]) and NAME not in names[0] and sorted(names[0] + [NAME]) == names[1]
    save(run / "discovery.json", {"skills": names, "matched": verified})
    print("discovery", names, "matched", verified, flush=True)


def finish(case, arm, before, after, record):
    inspection = inspect_files(case, before, after)
    record.update(inspection)
    record["candidate"] = record["response"]
    if "asset" in case and case["mode"] != "diagnosis":
        data = after.get(case["asset"]) or b""
        record["candidate"] = data.decode(errors="replace")
        if not data.strip():
            record["failures"].append("empty or missing manuscript")
    return exposure(record, arm)


def retrace(run, ids):
    for ident in ids:
        for file in (run / "raw" / ident).glob("*/*/record.json"):
            row = load(file)
            events = file.parent / "events.jsonl"
            if events.exists() and row["status"] == "done" and "conditions" not in row:
                row.update(evidence(events.read_text()))
                save(file, exposure(row, file.parents[1].name))


def write_case(args, run, config, case, key, arm):
    source = initial(case)
    for index in range(len(case.get("rounds", [""]))):
        out = run / "raw" / case["id"] / arm / str(index + 1)
        record = out / "record.json"
        if record.exists() and load(record)["status"] == "done":
            if source is not None:
                source = (out / "draft").read_bytes()
            continue
        prompt = writer_prompt(case, arm, index)
        guard(prompt, key, "writer")
        if record.exists():
            # Preserve unsuccessful attempts when resuming the same arm.
            archive = out / "attempts" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
            archive.mkdir(parents=True)
            for name in ("record.json", "events.jsonl", "stderr.log"):
                if (out / name).exists():
                    (out / name).rename(archive / name)
        if args.blocked:
            save(record, {"status": "blocked", "reason": args.blocked})
            break
        if args.action == "prepare":
            if (out / "request.json").exists():
                request = load(out / "request.json")
                require(request["prompt"] == prompt, "manual input drift")
                root = Path(request["workspace"])
                require(root.is_dir(), "missing manual workspace, choose another run")
            else:
                root = Path(tempfile.mkdtemp(prefix="manuscript-")).resolve()
                prepare(root, case, arm, source)
                save(out / "request.json", {"workspace": str(root), "prompt": prompt})
            print(case["id"], arm, index + 1, root, out / "request.json")
            break
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            before = prepare(root, case, arm, source)
            if args.action == "import":
                manual = out / "manual.json"
                if not manual.exists():
                    break
                request = load(out / "request.json")
                require(request["prompt"] == prompt, "manual input drift")
                root = Path(request["workspace"]).resolve()
                require(not root.is_relative_to(ROOT) and root.name.startswith("manuscript-")
                        and root.parent == Path(tempfile.gettempdir()).resolve(), "unsafe workspace")
                item = load(manual)
                require(item["response"].strip() and item["conditions"].strip(), "manual record")
                result = dict(status="done", response=item["response"], reads=[], commands=[],
                              conditions=item["conditions"])
                if (out / "manual.jsonl").exists():
                    result.update(evidence((out / "manual.jsonl").read_text()))
            else:
                result = invoke(config, root, prompt, out, args.timeout)
            if result["status"] == "done":
                after = inventory(root)
                finish(case, arm, before, after, result)
                if args.action == "import":
                    result["isolation"] = "uncertain"
                if source is not None:
                    source = after.get(case["asset"]) or b""
                    out.mkdir(parents=True, exist_ok=True)
                    (out / "draft").write_bytes(source)
            save(record, result)
            print(case["id"], arm, index + 1, result["status"], result.get("reads"),
                  result.get("failures"), flush=True)
            if result["status"] != "done":
                break


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "fingerprint", "probe", "write", "prepare",
                                          "import", "retrace", "export", "judge", "ingest", "recover", "summary"])
    parser.add_argument("--run", default="pilot")
    parser.add_argument("--set", choices=["development", "holdout", "routing", "all"],
                        default="development")
    parser.add_argument("--case", nargs="+")
    parser.add_argument("--model", default="gpt-6.3-astra")
    parser.add_argument("--effort", default="low")
    parser.add_argument("--seed", type=int, default=7319)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--jobs", type=int, choices=(1, 2, 3), default=1)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--show-descriptions", action="store_true",
                        help="include skill descriptions in CLI discovery probes and writer sessions")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--blocked", help="record a reason for unavailable work")
    parser.add_argument("--frozen", help="required SHA-256 to generate reserved cases")
    parser.add_argument("--role", choices=["reader", "fidelity", "comparison", "instruction", "all"],
                        default="all")
    args = parser.parse_args()
    if args.action == "check":
        return check()
    digest = fingerprint(SKILL)
    if args.action == "fingerprint":
        print(digest)
        return
    require(args.timeout > 0, "timeout must be positive")
    require(re.fullmatch("[a-zA-Z0-9_-]+", args.run), "invalid run name")
    cases, keys = fixtures()
    ids = args.case or [k for k, c in cases.items() if args.set in ("all", c.get("split", "routing"))]
    require(len(ids) == len(set(ids)) and set(ids) <= cases.keys(), "unknown or repeated case")
    run = RESULTS / args.run
    config = dict(runtime=digest, model=args.model, effort=args.effort, seed=args.seed,
                  exposure="complete-entry")
    config["assessment"] = "complete-span-v2"
    if args.show_descriptions:
        config["show_descriptions"] = True
    if args.dry_run:
        print(args.action, config, ids)
        return
    manifest = run / "config.json"
    if manifest.exists():
        existing = load(manifest)
        if args.action == "summary" and "assessment" not in existing:
            config.pop("assessment")
        require(existing == config, "runtime or settings changed, choose a separate run")
    else:
        save(manifest, config)
    if args.action in ("write", "judge", "probe") and not args.blocked:
        require(args.live, "model calls require --live")
    if args.action == "retrace":
        return retrace(run, ids)
    if args.action == "probe":
        if args.blocked:
            return save(run / "discovery.json", {"matched": False, "reason": args.blocked})
        return probe(run, config, args.timeout)
    if args.action in ("prepare", "write", "import"):
        if any(cases[i].get("split") == "holdout" for i in ids) and not args.blocked:
            require(args.frozen == digest, "supply the frozen runtime fingerprint")
        if args.action == "write" and not args.blocked:
            require(load(run / "discovery.json")["matched"], "run a matched discovery probe first")
        tasks = [(i, a) for i in ids for a in (("routing",) if "prompt" in cases[i] else ARMS)]
        with ThreadPoolExecutor(args.jobs) as pool:
            futures = [pool.submit(write_case, args, run, config, cases[i], keys[i], a)
                       for i, a in tasks]
            for future in futures:
                future.result()
    else:
        from assess import evaluate
        evaluate(args, run, config, [cases[i] for i in ids], keys)


if __name__ == "__main__":
    main()
