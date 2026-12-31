"""Check local routes without depending on table layout or descriptive copy."""
from pathlib import Path
import re
import tempfile
import unittest
from urllib.parse import urlsplit

from check_release_integrity import IntegrityError, validate_markdown_links


ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "README.md"
INDEX = ROOT / "docs/evaluations/README.md"


def links(page, content=None):
    for raw in re.findall(r"\]\(([^)]+)\)", page.read_text() if content is None else content):
        link = urlsplit(raw.strip("<>"))
        if not link.scheme:
            target = (page.parent / link.path).resolve() if link.path else page
            yield target, link.fragment


def headings(page):
    for title in re.findall(r"^#+\s+(.+)$", page.read_text(), re.MULTILINE):
        yield re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def suite_guides(root):
    # Follow linked sub-suites without treating synthetic fixture projects as guides.
    evals = root / "evals"
    guides = {p / "README.md" for p in evals.iterdir()
              if p.is_dir() and not p.name.startswith(".")}
    for guide in guides:
        if not guide.is_file() or guide.is_symlink():
            raise IntegrityError(f"missing or linked suite guide: {guide.relative_to(root)}")
    pending = list(guides)
    while pending:
        for target, _ in links(pending.pop()):
            if (target.name == "README.md" and target.is_relative_to(evals)
                    and target.is_file() and target not in guides):
                guides.add(target)
                pending.append(target)
    return sorted(guides)


class Navigation(unittest.TestCase):
    def test_relative_targets_and_fragments(self):
        pages = [HOME, INDEX, ROOT / "GETTING_STARTED.md", ROOT / "CONTRIBUTING.md",
                 ROOT / "CHANGELOG.md", ROOT / "evals/README.md",
                 *suite_guides(ROOT),
                 INDEX.parent / "angze-repo-structure-pilot.md",
                 INDEX.parent / "angze-repo-structure-collection.md"]
        validate_markdown_links(ROOT, pages)
        for page in pages:
            for target, fragment in links(page):
                if fragment:
                    self.assertIn(fragment, set(headings(target)), f"{page} -> {target}")

    def test_suite_directory_requires_its_own_guide(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            nested = root / "evals/demo/example"
            nested.mkdir(parents=True)
            (nested / "README.md").touch()
            with self.assertRaisesRegex(IntegrityError, "evals/demo/README.md"):
                suite_guides(root)

    def test_suite_guides_cover_examples_and_frozen_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            suite = root / "evals/demo"
            case = suite / "example"
            case.mkdir(parents=True)
            (suite / "README.md").write_text(
                "[Site](example/index.html) [Replay](example/README.md)")
            (case / "README.md").write_text("[Record](baseline_freeze.json)")
            assets = [case / "index.html", case / "baseline_freeze.json"]
            for asset in assets:
                asset.touch()
            self.assertEqual(validate_markdown_links(root, suite_guides(root)), 3)
            for asset in assets:
                asset.unlink()
                with self.assertRaises(IntegrityError):
                    validate_markdown_links(root, suite_guides(root))
                asset.touch()

    def test_catalogue_and_evidence_coverage(self):
        packages = {p.name for p in (ROOT / "skills").iterdir()
                    if p.is_dir() and not p.name.startswith(".")}
        entries = [p.parent.name for p, _ in links(HOME)
                   if p.name == "SKILL.md" and p.parent.parent == ROOT / "skills"]
        routes = [fragment for p, fragment in links(HOME) if p == INDEX and fragment]
        self.assertCountEqual(packages, entries)
        self.assertEqual(entries, routes)
        sections = re.split(r"^## +(.+)$", INDEX.read_text(), flags=re.MULTILINE)
        self.assertCountEqual(packages, sections[1::2])
        for name, body in zip(sections[1::2], sections[2::2], strict=True):
            self.assertIn((ROOT / "evals" / name, ""), set(links(INDEX, body)))
        suites = {p.name for p, _ in links(INDEX) if p.parent == ROOT / "evals" and p.is_dir()}
        self.assertEqual(packages, suites)

    def test_evidence_records_are_reachable(self):
        linked = {p for p, _ in links(INDEX)}
        records = set(INDEX.parent.glob("*.md")) - {INDEX}
        self.assertFalse(records - linked, records - linked)
