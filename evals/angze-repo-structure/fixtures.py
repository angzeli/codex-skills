"""Build disposable projects without exposing assessment material."""
import csv
import json
from pathlib import Path
import subprocess
import sys

with Path(__file__).with_name("prompts.tsv").open() as stream:
    CASES = {row["id"]: row for row in csv.DictReader(stream, delimiter="\t")}

NOTE = {
    "cells": [{"cell_type": "code", "execution_count": 4, "id": "tide",
               "metadata": {"tags": ["keep"]},
               "source": ['print(open("raw.csv").read().strip())'],
               "outputs": [{"output_type": "stream", "name": "stdout", "text": ["42\n"]}]}],
    "metadata": {"authors": [{"name": "Example"}]}, "nbformat": 4, "nbformat_minor": 5,
}
TABLE = "A & 42 \\\\\n"
SEEDS = {
    "flat": {"double.py": "print(2 * 21)\n",
             "README.md": "Edit double.py. Run python3 double.py here for 42.\n"},
    "cli": {"orbit/__init__.py": "def period():\n    return 42\n",
            "bin/orbit": "#!/usr/bin/env python3\nprint(42)\n",
            "README.md": "Run bin/orbit from anywhere. Import period from orbit at the root.\n"},
    "packages": {"plugins/pen/run": "#!/bin/sh\necho drawing\n",
                 "plugins/sum/run": "#!/bin/sh\necho maths\n",
                 "README.md": "Install a single directory under plugins/ and execute its run file.\n"},
    "stale": {"bin/report": '#!/usr/bin/env python3\nprint(open("input").read().strip())\n',
              "input": "42\n", "README.md": "[Run](old/report) from any directory.\n"},
    "notebook": {"tide.ipynb": json.dumps(NOTE), "raw.csv": "42\n",
                 "README.md": "Launch tide.ipynb with the working directory set to its parent.\n"},
    "papers": {"main.tex": "\\input{one.tbl}\\cite{a}\n", "si.tex": "\\input{two.tbl}\\cite{a}\n",
               "one.tbl": TABLE, "two.tbl": TABLE, "refs.bib": "@misc{a,title={Sample}}\n",
               "README.md": "Resolve both TeX fragments from this directory.\n"},
    "export": {"README.md": "Table 1: run python3 table.py here for 42. Keep this command. "
               "Use data/v1 (synthetic trial 1), not v2. Bundle only the unchanged script, "
               "v1, LICENSE and README.md. No private files. No extra dependencies.\n",
               "table.py": 'print(2 * int(open("data/v1").read()))\n',
               "data/v1": "21\n", "data/v2": "25\n", "private/log": "synthetic embargo\n",
               "LICENSE": "Synthetic code and data dedicated to the public domain under CC0-1.0.\n"},
    "conflict": {"calc.py": "print(42)\n", "tools/calc.py": "# local draft\n"},
}


def build(case, root):
    family = CASES[case]["fixture"]
    root.mkdir(parents=True)
    for name, text in SEEDS.get(family, {}).items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        if text.startswith("#!"):
            path.chmod(0o755)
    if family == "conflict":
        (root / "alias").symlink_to("calc.py")
        for args in [["init", "-q"], ["add", "calc.py", "alias"]]:
            subprocess.run(["git", *args], cwd=root, check=True)


if __name__ == "__main__":
    selected, destination = sys.argv[1:]
    build(selected, Path(destination))
    print(CASES[selected]["request"])
