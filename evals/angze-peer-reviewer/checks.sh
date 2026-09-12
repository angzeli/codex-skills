#!/usr/bin/env bash
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
"${ANGZE_PEER_REVIEWER_PYTHON:-python3}" - "$script_dir" <<'PY'
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

suite = Path(sys.argv[1]).resolve()
repo = suite.parents[1]
runtime = repo / "skills" / suite.name
config = json.loads((runtime / "references/configuration.json").read_text())
expected_enums = {
    "manuscript_type": ["auto", "review", "perspective", "original-research", "proposal"],
    "severity": ["mild", "standard", "harsh", "adversarial"],
    "scope": ["argument-only", "evidence-aware", "full-scientific"],
    "reviewer_lens": ["domain", "methods", "editor", "skeptical-generalist"],
    "revision_budget": ["text-only", "literature+analysis", "new-work-allowed"],
    "mode": ["review", "revision-audit", "panel"],
}
assert config["enums"] == expected_enums, "enum contract changed"
assert config["defaults"] == dict(zip(expected_enums, [
    "auto", "standard", "evidence-aware", "domain", "literature+analysis", "review"
])), "default contract changed"
expected_presets = {
    "mild": ("mild", "argument-only", "domain", "text-only"),
    "standard": ("standard", "evidence-aware", "domain", "literature+analysis"),
    "harsh": ("harsh", "evidence-aware", "domain", "literature+analysis"),
    "reviewer-2": ("adversarial", "full-scientific", "domain", "new-work-allowed"),
    "editor": ("harsh", "argument-only", "editor", "text-only"),
    "methods": ("harsh", "full-scientific", "methods", "new-work-allowed"),
}
assert set(config["presets"]) == set(expected_presets)
for name, values in expected_presets.items():
    expected = dict(zip(("severity", "scope", "reviewer_lens", "revision_budget"), values))
    expected["manuscript_type"] = "auto"
    assert config["presets"][name] == expected, f"preset contract changed: {name}"
print("PASS canonical enum, default, and preset data (not natural-language interpretation)")

# Resolve actual links, including transitive runtime references, without reading external data.
for root in (runtime, suite):
    for path in root.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            parsed = urlsplit(link.strip("<>"))
            if parsed.scheme or not parsed.path:
                continue
            target = (path.parent / unquote(parsed.path)).resolve()
            assert target.exists(), f"broken link in {path.relative_to(repo)}: {link}"
            if root == runtime:
                assert target.is_relative_to(runtime), f"runtime dependency escapes package: {link}"
for path in runtime.rglob("*"):
    if path.is_symlink():
        assert path.resolve().exists() and path.resolve().is_relative_to(runtime), "external/broken runtime symlink"
print("PASS runtime self-containment and runtime/evaluation Markdown file links")

try:
    import yaml
except ImportError:
    print("SKIP YAML metadata and prompt checks: PyYAML unavailable in selected interpreter")
else:
    skill_text = (runtime / "SKILL.md").read_text()
    frontmatter = yaml.safe_load(skill_text.split("---", 2)[1])
    assert frontmatter["name"] == runtime.name
    assert isinstance(frontmatter["description"], str) and len(frontmatter["description"]) >= 40
    metadata = yaml.safe_load((runtime / "agents/openai.yaml").read_text())
    assert metadata["interface"]["display_name"] == "Angze Peer Reviewer"
    assert 25 <= len(metadata["interface"]["short_description"]) <= 64
    assert "$" + runtime.name in metadata["interface"]["default_prompt"]
    assert metadata["policy"]["allow_implicit_invocation"] is True
    prompts = yaml.safe_load((suite / "prompts.yaml").read_text())
    assert prompts["skill"] == runtime.name and prompts["schema_version"] == 1
    assert prompts["status"] == "designed-not-run"
    ids = set()
    for case in prompts["cases"]:
        assert case["id"] not in ids, "duplicate prompt ID"
        ids.add(case["id"])
        assert case["kind"] in {"positive", "negative", "boundary"}
        assert isinstance(case["prompt"], str) and case["prompt"].strip()
        assert isinstance(case["expected"], str) and case["expected"].strip()
        assert isinstance(case["fixtures"], list)
        for filename in case["fixtures"]:
            fixture = (suite / "fixtures" / filename).resolve()
            assert fixture.is_relative_to(suite / "fixtures") and fixture.is_file(), filename
    print(f"PASS YAML frontmatter/UI metadata and {len(ids)} designed prompt records with fixture links")
print("No model behavior, scientific judgment, routing, or A/B effectiveness was evaluated.")
PY
