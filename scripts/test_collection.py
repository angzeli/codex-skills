"""Public command regressions in a disposable checkout with a fake home."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class Collection(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory(prefix="collection tests ")
        self.addCleanup(work.cleanup)
        self.home = Path(work.name).resolve()
        self.root = self.home / "checkout with spaces"
        self.scripts = self.root / "scripts"
        self.scripts.mkdir(parents=True)
        for script in Path(__file__).parent.glob("*.sh"):
            shutil.copy(script, self.scripts)
        self.install = self.home / "test links"
        self.link = self.install / "demo"
        self.shims = self.home / "tools"
        self.shims.mkdir()
        self.package("demo")
        self.source = self.root / "skills/demo"

    def package(self, name):
        runtime = self.root / "skills" / name
        runtime.mkdir(parents=True)
        (runtime / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: Synthetic package for independent contract testing.\n---\n"
        )
        (self.root / "evals" / name).mkdir(parents=True)

    def shim(self, name, command):
        script = self.shims / name
        script.write_text(f"#!/bin/sh\n{command}\n")
        script.chmod(0o755)

    def cli(self, name, *args, status=0):
        env = dict(os.environ, HOME=str(self.home), CODEX_SKILLS_INSTALL_ROOT=str(self.install),
                   PATH=f"{self.shims}:{os.environ['PATH']}")
        result = subprocess.run([self.scripts / f"{name}.sh", *args], env=env, cwd=self.home,
                                capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, status, result)
        self.assertFalse((self.home / ".agents").exists())
        return result.stdout + result.stderr

    def test_public_usage(self):
        for script in self.scripts.glob("*.sh"):
            if script.name == "collection.sh":
                continue
            self.assertTrue(os.access(script, os.X_OK))
            self.assertIn("usage", self.cli(script.stem, "--help"))
            self.cli(script.stem, "a", "b", status=2)
        self.cli("install_skill", "--dry-run", "--dry-run", "demo", status=2)
        self.cli("run_fixture_checks", "../escape", status=2)
        self.assertFalse(self.install.exists())

    def test_clean_order_manual_skip_and_suite_failure(self):
        self.package("abc")
        (self.root / "skills/.cache").mkdir()
        self.assertEqual(self.cli("list_skills"), "abc\ndemo\n")
        self.assertIn("All 2", self.cli("check_all_skills"))
        self.assertIn("SKIP", self.cli("run_fixture_checks", "demo"))
        (self.root / "evals/abc/checks.sh").write_text("exit 9\n")
        self.assertIn("FAIL", self.cli("run_fixture_checks", status=1))
        self.cli("install_all_skills", "--dry-run")
        self.assertFalse(self.install.exists())
        self.cli("install_all_skills")
        self.assertEqual(sorted(p.name for p in self.install.iterdir()), ["abc", "demo"])

    def test_incomplete_sibling_blocks_bulk_writes(self):
        bad = self.root / "skills/unfinished"
        bad.mkdir()
        (bad / "content.md").touch()
        self.assertEqual(self.cli("list_skills"), "demo\n")
        self.assertIn("skills/unfinished/SKILL.md", self.cli("check_all_skills", status=1))
        self.cli("install_all_skills", status=1)
        self.assertFalse(self.install.exists())

    def test_required_suite_cannot_skip(self):
        self.cli("run_fixture_checks", "--require-checks", status=2)
        args = ("run_fixture_checks", "--require-checks", "demo")
        self.assertIn("evals/demo/checks.sh", self.cli(*args, status=1))
        checker = self.root / "evals/demo/checks.sh"
        checker.write_text("exit 7\n")
        self.assertIn("FAIL", self.cli(*args, status=1))
        checker.write_text("echo checked\n")
        self.assertIn("checked", self.cli(*args))

    def test_invalid_names_never_dispatched(self):
        for name in ("Bad", "two words", "demo*", "two\nlines", "a--b"):
            self.package(name)
        for command in ("list_skills", "check_all_skills", "install_all_skills", "run_fixture_checks"):
            self.assertIn("invalid", self.cli(command, status=1))
        self.assertFalse(self.install.exists())

    def test_failed_enumeration_never_passes_or_installs(self):
        self.shim("find", '/usr/bin/find "$@"\nexit 9')
        for command in ("list_skills", "check_all_skills", "install_all_skills", "run_fixture_checks"):
            self.cli(command, status=1)
        self.assertFalse(self.install.exists())

    def test_pairing(self):
        (self.root / "evals/demo").rename(self.root / "evals/orphan")
        for command in ("check_all_skills", "run_fixture_checks"):
            output = self.cli(command, status=1)
            self.assertIn("evals/demo", output)
            self.assertIn("evals/orphan", output)
        self.cli("run_fixture_checks", "orphan", status=1)
        self.cli("install_all_skills", status=1)
        self.assertFalse(self.install.exists())

    def test_linked_suite_cannot_be_silently_omitted(self):
        self.package("linked")
        suite = self.root / "evals/linked"
        target = self.home / "linked suite"
        suite.rename(target)
        (target / "checks.sh").write_text("exit 9\n")
        suite.symlink_to(target)
        for command in ("check_all_skills", "run_fixture_checks", "install_all_skills"):
            self.assertIn("evals/linked", self.cli(command, status=1))
        self.assertIn("evals/linked", self.cli("run_fixture_checks", "linked", status=1))
        self.assertFalse(self.install.exists())

    def test_bad_reference_and_wrong_identity(self):
        entry = self.source / "SKILL.md"
        original = entry.read_text()
        for text in (original + "[guide](missing.md)", original.replace("demo", "other")):
            entry.write_text(text)
            self.assertIn("skills/demo/SKILL.md", self.cli("check_all_skills", status=1))
            self.cli("install_all_skills", status=1)
        self.assertFalse(self.install.exists())

    def test_source_directory_is_never_backed_up(self):
        self.install.symlink_to(self.source.parent)
        for root in (self.install, self.source.parent):
            self.install = root
            self.assertIn("runtime source", self.cli("install_skill", "demo", status=1))
            self.assertFalse(self.source.is_symlink())
            self.assertEqual(list(root.iterdir()), [root / "demo"])
            self.assertTrue((self.source / "SKILL.md").is_file())

    def test_install_root_cannot_displace_or_pollute_packages(self):
        suites = self.root / "evals"
        suite = suites / "demo"
        alias = self.home / "suite alias"
        alias.symlink_to(suite)
        for root in (suites, self.source / "new/links", alias / "links"):
            self.install = root
            self.cli("install_skill", "--dry-run", "demo", status=1)
            self.cli("install_skill", "demo", status=1)
            self.cli("install_all_skills", status=1)
            self.assertEqual(list(suites.iterdir()), [suite])
            self.assertFalse(suite.is_symlink())
            self.assertFalse((suite / "links").exists())
            self.assertFalse((self.source / "new").exists())

    def test_bulk_preflight_protects_checkout_before_writing(self):
        self.package("abc")
        self.install = self.home
        self.root = self.root.rename(self.home / "demo")
        self.scripts = self.root / "scripts"
        self.cli("install_all_skills", status=1)
        self.assertFalse((self.home / "abc").exists())
        self.assertTrue((self.root / "skills/demo/SKILL.md").is_file())

    def test_existing_reference_outside_package_is_invalid(self):
        (self.root / "README.md").write_text("collection guide")
        entry = self.source / "SKILL.md"
        original = entry.read_text()
        for ref in ("../../README.md", "../demo/SKILL.md"):
            entry.write_text(original + f"[guide]({ref})\n")
            self.assertIn(ref, self.cli("check_skill", "demo", status=1))
            self.cli("check_all_skills", status=1)
            self.cli("install_all_skills", status=1)
        self.assertFalse(self.install.exists())

    def test_reference_definitions_use_the_same_package_boundary(self):
        (self.root / "README.md").write_text("collection guide")
        entry = self.source / "SKILL.md"
        original = entry.read_text() + "\n[Shared][guide]\n\n"
        for definition in ("[guide]: ../../README.md", "[guide]:\n  <../../README.md>",
                           '[guide]: missing.md "Missing guide"'):
            with self.subTest(definition=definition):
                entry.write_text(original + definition + "\n")
                self.assertIn("SKILL.md", self.cli("check_skill", "demo", status=1))
        self.cli("install_skill", "demo", status=1)
        self.assertFalse(self.install.exists())

    def test_heading_fragments_in_links_and_definitions(self):
        entry = self.source / "SKILL.md"
        guide = self.source / "user guide.md"
        guide.write_text("## First steps!\n## First steps!\n```\n# Sample\n```\n")
        valid = (entry.read_text() + "\n# Getting started\n[Start](#getting-started)\n"
                 "[Guide][read] [Again](<user guide.md#first-steps-1>)\n"
                 '[read]: <user guide.md#first-steps> "Guide"\n'
                 "[remote]: https://example.org/page#external\n"
                 "`[example](#missing)`\n```md\n[example]: ../../README.md\n```\n")
        entry.write_text(valid)
        self.cli("check_skill", "demo")
        for bad in ("[Bad](#missing)", "[Bad](<user guide.md#missing>)",
                    "[bad]: <user guide.md#sample>"):
            with self.subTest(bad=bad):
                entry.write_text(valid + "\n" + bad + "\n")
                self.assertIn("missing heading", self.cli("check_skill", "demo", status=1))

    def test_runtime_links_must_be_portable(self):
        guide = self.source / "guide.md"
        guide.write_text("# Example\n")
        (self.root / "outside").touch()
        link = self.source / "alias"
        for target in ("../../outside", ".", "missing", guide):
            link.symlink_to(target)
            self.assertIn("alias", self.cli("check_skill", "demo", status=1))
            link.unlink()
        link.symlink_to("guide.md")
        refs = self.source / "refs"
        refs.mkdir()
        (refs / "intro.md").write_text("[guide](../alias#example)")
        isolated = self.home / "standalone"
        self.scripts = Path(shutil.copytree(self.scripts, isolated / "scripts"))
        shutil.copytree(self.source, isolated / "skills/demo", symlinks=True)
        self.cli("check_skill", "demo")

    def test_preview_idempotence_and_relative_link(self):
        self.cli("install_skill", "--dry-run", "demo")
        self.assertFalse(self.install.exists())
        self.cli("install_skill", "demo")
        self.assertEqual(self.link.resolve(), self.source)
        self.assertIn("Already", self.cli("install_skill", "demo"))
        self.link.unlink()
        relative = os.path.relpath(self.source, self.install)
        self.link.symlink_to(relative)
        self.assertIn("Already", self.cli("install_skill", "demo"))
        self.assertEqual(os.readlink(self.link), relative)
        self.assertEqual(list(self.install.iterdir()), [self.link])

    def test_collision_file_directory_and_dangling_link(self):
        self.shim("date", "echo 20000101-000000")
        self.install.mkdir()
        backup = self.install / "demo.backup-20000101-000000"
        backup.write_text("prior")
        self.link.write_text("old")
        self.cli("install_skill", "--dry-run", "demo")
        self.assertEqual(self.link.read_text(), "old")
        self.cli("install_skill", "demo")
        self.assertEqual(backup.read_text(), "prior")
        self.assertEqual(Path(f"{backup}-1").read_text(), "old")
        self.link.unlink()
        self.link.mkdir()
        (self.link / "draft").touch()
        self.cli("install_skill", "demo")
        self.assertTrue((Path(f"{backup}-2") / "draft").is_file())
        self.link.unlink()
        self.link.symlink_to("missing")
        self.cli("install_skill", "demo")
        self.assertEqual(os.readlink(f"{backup}-3"), "missing")
        self.assertEqual(self.link.resolve(), self.source)

    def test_failed_backup_never_nests(self):
        self.link.mkdir(parents=True)
        (self.link / "draft").write_text("keep")
        self.shim("mv", "exit 9")
        output = self.cli("install_skill", "demo", status=1)
        self.assertNotIn("Preserved", output)
        self.assertNotIn("Installed", output)
        self.assertEqual(list(self.link.iterdir()), [self.link / "draft"])
        self.assertEqual((self.link / "draft").read_text(), "keep")

    def test_link_failure_restores(self):
        self.install.mkdir()
        self.link.write_text("old")
        self.shim("ln", "exit 9")
        self.assertIn("Restored", self.cli("install_skill", "demo", status=1))
        self.assertEqual(self.link.read_text(), "old")
        self.assertEqual(list(self.install.iterdir()), [self.link])

    def test_failed_restore_keeps_backup(self):
        self.install.mkdir()
        self.link.write_text("old")
        self.shim("ln", "exit 9")
        self.shim("mv", 'for arg do last=$arg; done\n'
                  'case "$last" in *.backup-*) exec /bin/mv "$@";; *) exit 9;; esac')
        output = self.cli("install_skill", "demo", status=1)
        self.assertNotIn("Restored", output)
        self.assertFalse(self.link.exists())
        self.assert_backup(output)

    def assert_backup(self, output):
        backup, = self.install.glob("demo.backup-*")
        self.assertIn(str(backup), output)
        self.assertEqual(backup.read_text(), "old")

    def test_new_object_survives_even_if_link_command_claims_success(self):
        self.install.mkdir()
        self.link.write_text("old")
        self.shim("ln", 'echo new > "$CODEX_SKILLS_INSTALL_ROOT/demo"')
        output = self.cli("install_skill", "demo", status=1)
        self.assertEqual(self.link.read_text(), "new\n")
        self.assert_backup(output)

    def test_directory_creation_failure(self):
        self.shim("mkdir", "exit 9")
        self.cli("install_skill", "demo", status=1)
        self.assertFalse(self.install.exists())
