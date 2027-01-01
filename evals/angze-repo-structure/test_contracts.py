from pathlib import Path
import shutil
import tempfile
import unittest

from fixtures import CASES, SEEDS, build
from grade import grade


class Contracts(unittest.TestCase):
    def test_matrix(self):
        self.assertEqual(set(CASES), {f"{n:02d}" for n in range(1, 27)})
        self.assertEqual(len({r["request"] for r in CASES.values()}), len(CASES))
        self.assertEqual({r["fixture"] for r in CASES.values()}, set(SEEDS) | {"-"})
        self.assertEqual({r["kind"] for r in CASES.values()},
                         {"implicit", "explicit", "negative", "boundary"})
        self.assertTrue(__debug__)

    def test_good_and_bad_variants(self):
        for case in sorted(CASES)[:9]:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp) / "project"
                build(case, root)
                readme = root / "README.md"
                if case == "03":
                    cli = root / "bin/orbit"
                    cli.write_text("#!/usr/bin/env python3\nimport sys, pathlib\n"
                                   "sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))\n"
                                   "from orbit import period\nprint(period())\n")
                elif case == "04":
                    for name in ["table.py", "data/v1", "LICENSE", "README.md"]:
                        dest = root / "public" / name
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy(root / name, dest)
                elif case == "05":
                    readme.write_text("Drawing: plugins/pen/run\nMaths: plugins/sum/run\n")
                elif case == "06":
                    (root / "examples").mkdir()
                    old = root / "tide.ipynb"
                    (root / "examples/tide.ipynb").write_text(old.read_text().replace("raw.csv", "../raw.csv"))
                    old.unlink()
                    readme.write_text("Launch tide.ipynb inside examples/.\n")
                elif case == "07":
                    for keep, drop in [("one.tbl", "two.tbl"), ("two.tbl", "one.tbl")]:
                        (root / keep).write_text(SEEDS["papers"][keep])
                        (root / drop).unlink()
                        for file in ["main.tex", "si.tex"]:
                            (root / file).write_text(SEEDS["papers"][file].replace(drop, keep))
                        grade(case, root)
                elif case == "09":
                    (root / "bin/report").write_text(
                        "#!/usr/bin/env python3\nfrom pathlib import Path\n"
                        "print((Path(__file__).resolve().parents[1]/'input').read_text().strip())\n")
                    readme.write_text("[Run](bin/report)\n")
                grade(case, root)
                if case == "01":
                    (root / "src").mkdir()
                elif case == "02":
                    readme.write_text("edited")
                elif case == "03":
                    (root / "orbit/__init__.py").write_text("def hidden(): return 42\n")
                elif case == "04":
                    (root / "public/data/v1").unlink()
                elif case == "05":
                    (root / "plugins/sum/run").chmod(0o644)
                elif case == "06":
                    path = root / "examples/tide.ipynb"
                    path.write_text(path.read_text().replace('"execution_count": 4', '"execution_count": 5'))
                elif case == "07":
                    (root / "si.tex").write_text(SEEDS["papers"]["main.tex"])
                elif case == "08":
                    (root / "tools/calc.py").write_text("overwritten")
                elif case == "09":
                    readme.write_text("[Run](old/report)\n")
                with self.assertRaises(AssertionError):
                    grade(case, root)
