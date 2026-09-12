# Angze Peer Reviewer v0.1.0 — experimental validation

Date: 2026-09-12. Implementation baseline: `main` at `a937b2a`, with a clean worktree and index. No pre-existing peer-reviewer draft was present. Scope is one independently installable instruction-first skill and its evaluation/catalogue integration; shared scripts and other skill behavior are unchanged.

## Status and evidence boundary

A/B testing deferred. Real-manuscript calibration pending. Reviewer realism, effectiveness, scientific validity, natural-language configuration interpretation, and implicit trigger behavior remain unverified. No real manuscript, private research, model evaluation calls, or nested review sessions were used. The synthetic prompt matrix is designed-not-run; no rubric scores have been assigned.

Canonical enum/default/preset data is consumed as runtime instruction support, without a CLI parser or review simulator. Deterministic checks test package data and integrity, never compliance with prose rules. Manual inspection covers instruction consistency and examples, not observed model behavior.

## Actual checks and installation

| Check | Actual result |
| --- | --- |
| `./scripts/list_skills.sh` | Discovered all five skills, including angze-peer-reviewer. |
| `./scripts/check_all_skills.sh` | All five packages passed shared frontmatter, name, personal-path, symlink, and local-reference checks. |
| `./scripts/run_fixture_checks.sh` | Ran once with the existing bundled Python on PATH. Peer-review canonical enum/default/preset data and self-containment checks passed. Code-style required checks and task-grader deterministic checks passed. Overall command failed because the existing plot-style suite could not import Matplotlib; no plot-style files were changed. |
| Optional portions of the full fixture run | Peer-review PyYAML checks skipped because PyYAML was unavailable. Code-style ShellCheck and PDF compilation skipped because ShellCheck/pdflatex were unavailable; LaTeX static contracts passed. Web-style and the legacy scientific-code-documenter evaluation directory had no checks.sh and were skipped. |
| Native Ruby `YAML.safe_load` inspection | Parsed new SKILL frontmatter, UI metadata, and prompts.yaml; checked skill name, UI fields and invocation policy, schema/status, unique IDs, case kinds, nonempty prompts/expectations, and all fixture references. All 23 designed prompt records passed these structural assertions. This supplies actual YAML validation despite the optional Python check being unavailable. |
| Optional skill-creator `quick_validate.py` | Could not run because its interpreter lacked PyYAML. This is not a PASS; shared checks and native YAML parsing provide the structural substitute. No dependencies were installed. |
| `./scripts/install_skill.sh --dry-run angze-peer-reviewer` | Previewed only this individual skill, with no existing destination conflict. |
| `./scripts/install_skill.sh angze-peer-reviewer` | Successfully installed to the default user discovery location, `$HOME/.agents/skills/angze-peer-reviewer`, through the existing installer. |

The scoped peer-review fixture suite was included in the full shared run; an identical second invocation was unnecessary. The plot-style failure is an environment dependency limitation in an unchanged suite, not evidence of a peer-review regression. No environment repair or unrelated skill change was attempted.

The installed symbolic link was resolved and confirmed to target this checkout's `skills/angze-peer-reviewer` package, with a readable SKILL.md entry point. A focused scan of all 22 changed files found no personal absolute paths or common credential/private-key patterns, and all Markdown file links resolved. Manual content and staged-diff inspection confirmed synthetic-only fixtures and the intended scope; `git diff --check` and `git diff --cached --check` passed. These scans are bounded checks, not a universal secret-detection guarantee.

Installation establishes the runtime link, not observed discovery or invocation in a new session. No push, tag, release, or remote change is part of this work. Remaining environment limitations are listed above; none blocks the installed instruction-first runtime.

## Future calibration

When the user supplies a manuscript, assess concrete output against the [rubric](../../evals/angze-peer-reviewer/rubric.md), including false positives and revision continuity. Keep private manuscripts and reports outside this repository. Do not treat structural success or a single future example as calibrated reviewer realism or decision prediction.
