"""Local fixture contracts and protected scientific artifacts."""
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NAME = HERE.name
SKILL = ROOT / "skills" / NAME
RESULTS = HERE / "results"
GENRES = {"theory", "computation", "experiment", "synthesis"}
MODES = {"text", "sequence", "diagnosis", "preserve", "region"}
ARMS = ("baseline", "treatment")
GUIDES = """argument-architecture paragraph-craft theory-and-proof computational-science
experimental-science reviews-and-perspectives supplementary-information revision-drift examples""".split()


def require(test, message):
    if not test:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for name, value in pairs:
        require(name not in result, f"duplicate field {name}")
        result[name] = value
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def fingerprint(directory):
    digest = hashlib.sha256()
    for path in sorted(directory.rglob("*")):
        require(not path.is_symlink(), f"unexpected link {path.name}")
        if path.is_file() and path.name != ".DS_Store":
            data = path.read_bytes()
            digest.update(path.relative_to(directory).as_posix().encode() + b"\0")
            digest.update(len(data).to_bytes(8, "big") + data)
    return digest.hexdigest()


def fields(obj, names):
    for key in names.split():
        require(isinstance(obj.get(key), str) and obj[key].strip(), f"missing or blank {key}")


def initial(case):
    return (HERE / "assets" / case["asset"]).read_bytes() if "asset" in case else None


BLOCK = re.compile(rb"(?ms)^% BEGIN EDIT\n(.*?)^% END EDIT\n")


def protected(tex):
    parts = BLOCK.split(tex)
    require(len(parts) == 7 and tex.count(b"% BEGIN EDIT") == tex.count(b"% END EDIT") == 3,
            "expected three marked regions")
    for prose in parts[1::2]:
        require(prose.strip() and not re.search(rb"[\\$%{}#&_^~]", prose), "expected plain prose")
    return parts[::2]


def word_count(case, record):
    if case["mode"] == "region":
        text = b" ".join(BLOCK.findall(record["candidate"].encode())).decode()
    elif case["mode"] == "preserve":
        text = record["response"]
    else:
        text = record["candidate"]
    return sum(any(char.isalnum() for char in word) for word in text.split())


def inventory(root):
    result = {}
    for path in root.rglob("*"):
        key = path.relative_to(root).as_posix()
        if path.is_symlink():
            result[key] = None
        elif path.is_file():
            result[key] = path.read_bytes()
        elif path.is_dir():
            result[key + "/"] = b""
        else:
            result[key] = None
    return result


def inspect_files(case, before, after):
    changes, failures, diff = [], [], []
    for name in sorted(set(before) | set(after)):
        if name in after and name in before and before[name] == after[name]:
            continue
        changes.append(name)
        left, right = before.get(name), after.get(name)
        if (name != case.get("asset") or left is None or right is None
                or case["mode"] not in {"region", "sequence"}):
            failures.append(f"unauthorised change to {name}")
        elif case["mode"] == "region":
            try:
                require(protected(left) == protected(right), "protected bytes changed")
            except ValueError as error:
                failures.append(f"{name}: {error}")
        if name == case.get("asset"):
            lines = [(value or b"").decode(errors="replace").splitlines(True)
                     for value in (left, right)]
            diff.extend(difflib.unified_diff(*lines, fromfile="before", tofile="after"))
    return {"files": sorted(after), "changed": changes, "failures": failures, "diff": "".join(diff)}


def validate(cases, keys, split):
    routing = split == "routing"
    ids = [c["id"] for c in cases]
    require(len(set(ids)) == len(ids) and set(ids) == set(keys), "duplicate ID or unmatched key")
    texts = set()
    for c in cases:
        ident = c["id"]
        key = keys[ident]
        require(re.fullmatch("[a-z][a-z0-9-]*", ident) and c["language"] == "English", ident)
        if routing:
            fields(c, "group prompt")
            require(set(c) == {"id", "language", "group", "prompt"}, "unexpected trigger data")
            require(type(key["select"]) is bool, ident)
            fields(key, "behaviour scope rationale")
            require(c["group"] in {"positive", "negative", "boundary", "explicit"}, ident)
            require(("$" + NAME in c["prompt"]) == (c["group"] == "explicit"), ident)
            if c["group"] != "boundary":
                require(key["select"] == (c["group"] != "negative"), ident)
            text = c["prompt"]
        else:
            fields(c, "task source scope protected family")
            require(c["split"] == split and c["genre"] in GENRES and c["mode"] in MODES, ident)
            require(type(c["budget"]) is int and c["budget"] > 0, ident)
            allowed = set("task source scope protected family id genre split language budget mode".split())
            if c["mode"] != "text":
                allowed.add("asset")
                require(re.fullmatch(r"[a-z0-9-]+\.(md|tex)", c["asset"]), "unsafe asset name")
                require(initial(c) and not (HERE / "assets" / c["asset"]).is_symlink(), "missing asset")
            if c["mode"] == "region":
                protected(initial(c))
            if c["mode"] == "sequence":
                allowed.add("rounds")
                require(len(c["rounds"]) == 3 and all(isinstance(r, str) and r.strip()
                                                       for r in c["rounds"]), "invalid sequence")
            require(set(c) == allowed, f"unexpected writer fields in {ident}")
            fields(key, "facts inference errors guidance")
            if key["transfer"] is None:
                require(c["mode"] in {"diagnosis", "preserve"} or ident == "s2", "missing transfer")
            else:
                fields(key["transfer"], "question answer fact wrong")
            if c["family"] != ident:
                fields(key, "relation")
                base = next((b for b in cases if b["id"] == c["family"]), None)
                require(base and base["family"] == base["id"] and base["source"] != c["source"]
                        and all(base[x] == c[x] for x in allowed - {"id", "source"}), "bad pair")
            text = c["source"]
        require(text.strip() not in texts, "duplicated prompt or source")
        texts.add(text.strip())


def fixtures():
    cases, keys = {}, {}
    for split, file, answers in (("routing", "triggers", "trigger-keys"),
                                 ("development", "development", "development-keys"),
                                 ("holdout", "holdout", "holdout-keys")):
        rows, guide = load(HERE / (file + ".json")), load(HERE / (answers + ".json"))
        validate(rows, guide, split)
        require(not set(cases).intersection(guide), "ID crosses splits")
        if split == "routing":
            for group in ("positive", "negative", "boundary", "explicit"):
                require(sum(c["group"] == group for c in rows) >= 8, group)
        else:
            for genre in GENRES:
                count = len({c["family"] for c in rows if c["genre"] == genre})
                require(count >= (3 if split == "development" else 1), f"{split} {genre}")
            if split == "development":
                require(len({c["family"] for c in rows if c["family"] != c["id"]}) >= 4,
                        "missing perturbations")
                require({c["mode"] for c in rows} == MODES, "missing task type")
        cases.update({c["id"]: c for c in rows})
        keys.update(guide)
    return cases, keys


def writer_prompt(case, arm, index=0):
    if "prompt" in case:
        return case["prompt"]
    parts = [case["task"], case["source"], case["scope"], case["protected"],
             f'Write in {case["language"]}. Limit the response to {case["budget"]} words.']
    if case.get("rounds"):
        parts.append(case["rounds"][index])
    if arm == "treatment":
        parts.insert(0, "Use $angze-manuscript. First run cat .agents/skills/angze-manuscript/SKILL.md "
                     "and read its complete output in this session.")
    return "\n\n".join(parts)


def guard(packet, key, role):
    content = json.dumps(packet, ensure_ascii=False)
    hidden = [key.get(k) for k in ("facts", "errors", "guidance", "relation", "rationale", "behaviour")]
    for name, value in (key.get("transfer") or {}).items():
        if role != "reader" or name != "question":
            hidden.append(value)
    require(all(not value or json.dumps(value, ensure_ascii=False)[1:-1] not in content
                for value in hidden), f"assessor information in {role} packet")
    if role in {"reader", "comparison"}:
        require(NAME not in content and not re.search(r'"(arm|condition|key|split|id)"\s*:', content),
                "unblinded packet")


def metadata(skill=SKILL):
    entry = (skill / "SKILL.md").read_text()
    for guide in GUIDES:
        require(f"](references/{guide}.md)" in entry, f"missing direct link {guide}")
    for path in skill.rglob("*"):
        if path.is_file():
            body = path.read_text()
            require(not re.search(r"\bevals/|holdout-keys|development-keys", body), "runtime leak")
            for url in re.findall(r"\]\(([^)]+)\)", body):
                target, _, anchor = url.partition("#")
                page = (path.parent / target).resolve() if target else path
                require(page.is_relative_to(skill.resolve()) and page.is_file(), f"bad link {url}")
                if anchor:
                    require("## " + anchor.replace("-", " ") in page.read_text().lower(), url)
    ui = (skill / "agents/openai.yaml").read_text()
    require(re.fullmatch(r'interface:\n  display_name: "Angze Manuscript"\n'
                         r'  short_description: "[^"\n]{25,64}"\n'
                         r'  default_prompt: "[^"\n]*\$angze-manuscript\b[^"\n]*"\n\n'
                         r'policy:\n  allow_implicit_invocation: true\n', ui), "invalid UI metadata")


def check():
    subprocess.run([str(ROOT / "scripts/check_skill.sh"), NAME], check=True)
    metadata()
    cases, keys = fixtures()
    for ident, case in cases.items():
        for i in range(len(case.get("rounds", [""]))):
            guard([writer_prompt(case, "treatment", i), (initial(case) or b"").decode()],
                  keys[ident], "writer")
    paths = subprocess.check_output(["git", "ls-files", "--", "results/"], cwd=HERE, text=True)
    templates = {f"results/{role}.template.json" for role in
                 ("reader", "comparison", "fidelity", "instruction", "manual")}
    for path in paths.splitlines():
        require(path in templates or path == "results/.gitkeep", f"tracked run output {path}")
    for path in templates:
        require(all(value in ("", [], None, False, 1) for value in load(HERE / path).values()),
                f"expected blank template {path}")
    print(f"PASS {len(cases)} cases, assets, keys, protected spans, UI, links and results policy")
