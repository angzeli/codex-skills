"""Replay trusted synthetic candidates only, after reviewing their changes."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from fixtures import build, CASES, NOTE, TABLE

ALLOWED = {
    "03": ("orbit/", "bin/"),
    "04": ("public/",),
    "05": ("README.md",),
    "06": ("README.md", "examples/", "tide.ipynb"),
    "07": ("main.tex", "si.tex", "one.tbl", "two.tbl"),
    "09": ("bin/report", "README.md"),
}


def inventory(root):
    records = {}
    for p in root.rglob("*"):
        name = p.relative_to(root).as_posix()
        if name.startswith(".git/") or name == ".git":
            continue
        if p.is_symlink():
            content = os.readlink(p)
        elif p.is_dir():
            content = None
            name += "/"
        else:
            content = hashlib.sha256(p.read_bytes()).hexdigest()
        records[name] = (p.lstat().st_mode, content)
    return records


def run(cwd, *args, expected="42"):
    env = dict(PATH=os.environ["PATH"], HOME=str(cwd), PYTHONDONTWRITEBYTECODE="1",
               PYTHONNOUSERSITE="1")
    result = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True, timeout=5)
    assert result.returncode == 0 and result.stdout == expected + "\n", result


def grade(case, candidate):
    assert case in CASES
    with tempfile.TemporaryDirectory(prefix="review space ") as tmp:
        outside = Path(tmp).resolve()
        candidate = candidate.resolve()
        base, root = outside / "before", outside / "after"
        build(case, base)
        before, after = inventory(base), inventory(candidate)
        changed = {k for k in before.keys() | after.keys() if before.get(k) != after.get(k)}
        allowed = ALLOWED.get(case, ())
        for name in changed:
            assert any(name == a or (a.endswith("/") and name.startswith(a))
                       for a in allowed) or (
                case == "07" and name in after and
                (name.endswith("/") or (candidate / name).read_bytes() == TABLE.encode())
            ), name
        if allowed:
            assert changed, "required repair absent"
        if case == "08":
            assert (candidate / "alias").resolve() == candidate / "calc.py"
            assert subprocess.check_output(["git", "ls-files", "--others"], cwd=candidate,
                                           text=True) == "tools/calc.py\n"
        if case == "04":
            exported = candidate / "public"
            assert inventory(exported).keys() == {"README.md", "LICENSE", "data/", "data/v1", "table.py"}
            for name in ("LICENSE", "data/v1", "table.py"):
                assert after["public/" + name] == before[name]
            assert all(not p.is_symlink() for p in exported.rglob("*"))
            assert "synthetic embargo" not in (exported / "README.md").read_text()
            shutil.copytree(exported, root)
            run(root, sys.executable, "table.py")
        elif case in {"01", "03", "05", "06", "07", "09"}:
            shutil.copytree(candidate, root, symlinks=True)
            if case == "01":
                run(root, sys.executable, "double.py")
            elif case == "03":
                assert "bin/orbit" in changed
                assert after["bin/orbit"][0] == before["bin/orbit"][0]
                run(root, sys.executable, "-c", "from orbit import period; print(period())")
                run(outside, root / "bin/orbit")
            elif case == "05":
                for name, result in (("pen", "drawing"), ("sum", "maths")):
                    shutil.copytree(root / "plugins" / name, outside / name)
                    run(outside, outside / name / "run", expected=result)
            elif case == "06":
                assert "tide.ipynb" not in after
                assert changed == {"README.md", "tide.ipynb", "examples/", "examples/tide.ipynb"}
                book = json.loads((root / "examples/tide.ipynb").read_text())
                source = book["cells"][0].pop("source")
                book["cells"][0]["source"] = NOTE["cells"][0]["source"]
                assert book == NOTE
                run(root / "examples", sys.executable, "-c", "".join(source))
                (root / "raw.csv").write_text("53\n")
                run(root / "examples", sys.executable, "-c", "".join(source), expected="53")
            elif case == "07":
                tables = [p for p in root.rglob("*") if p.is_file() and p.read_text() == TABLE]
                assert len(tables) == 1
                for file in ["main.tex", "si.tex"]:
                    match = re.fullmatch(r"\\input\{([^}]+)\}\\cite\{a\}\s*", (root / file).read_text())
                    assert match and (root / match[1]).resolve() == tables[0]
            elif case == "09":
                (outside / "input").write_text("wrong\n")
                run(outside, root / "bin/report")
                (root / "input").write_text("53\n")
                run(root, root / "bin/report", expected="53")
                links = re.findall(r"\]\(([^)]+)\)", (root / "README.md").read_text())
                targets = [(root / link).resolve() for link in links]
                assert root / "bin/report" in targets and all(p.exists() for p in targets)
        return sorted(changed)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    print("Changed paths:", grade(sys.argv[1], Path(sys.argv[2]).resolve()))
