# Angze Peer Reviewer v0.2.0 — experimental calibration

This is an evidence-driven calibration release preserving the v0.1.0 architecture, not a redesign or validated reviewer realism. Implementation baseline: `main` at `10e2d06`, clean worktree and index. Five-dimensional configuration, defaults, six presets, and three modes are unchanged.

## Evidence and privacy boundary

The user reports limited real-manuscript calibration across a computational Supporting Information section, a scientific Review, and a revised Review reassessment. Reported strengths include severity without forced Major findings, genre-appropriate scrutiny, respected revision budgets, concerns disappearing or downgrading after revision, and fairness filtering. These are user-supplied behavioral observations, not independently inspected private-review results or scores from this implementation task.

No private manuscripts or reports were opened or imported for this patch. No manuscript titles, identities, scientific claims, quotations, citation combinations, figures, data, or private paths are included as calibration evidence. Real-manuscript calibration remains limited; human scientific judgment remains mandatory. Reviewer realism, editorial prediction, and comprehensive scientific validity are unvalidated. No new large A/B campaign or model-comparison experiment was performed.

## Calibration changes

- Recommendations derive from supported materiality and confidence, without a severity-to-decision mapping.
- Independently resolvable concerns remain separately trackable; genuine root-cause duplicates still merge.
- Generic synthesis/framework/taxonomy demands require a concrete manuscript-specific failure.
- Ordinary verification summaries retain source, purpose, and access limits without automatic forensic logs.
- Optional prior-review-blinded reassessment freezes the fresh pass before old-review exposure; it preserves old audit criteria, records new issues separately, and discloses prior exposure/configuration limits without claiming independent execution.
- Potential finding impact and confidence remain distinct; likelihood and extra metadata appear only when informative.

Nine [new synthetic cases](../../evals/angze-peer-reviewer/prompts.yaml) reuse existing audit fixtures and one invented excerpt collection. All 32 prompt records remain **designed-not-run**. No semantic parser, model simulator, orchestration, scoring system, or new configuration option was added. The [rubric](../../evals/angze-peer-reviewer/rubric.md) is updated but unscored; [v0.1.0 evidence](angze-peer-reviewer-v0.1.0.md) remains unchanged.

## Execution record

| Check | Actual result |
| --- | --- |
| `./scripts/check_all_skills.sh` | All five packages passed; includes the focused peer-review frontmatter/name/reference checks. |
| `PYTHONDONTWRITEBYTECODE=1 ./scripts/run_fixture_checks.sh` | Run once, including the complete peer-review suite. Peer-review canonical configuration data and package/reference integrity passed. Code-style required checks and task-grader deterministic checks passed. The overall command failed because the unchanged plot-style suite lacks Matplotlib in the selected Python, reproducing the v0.1.0 environment limitation. |
| Optional validation portions | Peer-review YAML assertions skipped in Python because PyYAML is unavailable. ShellCheck and pdflatex checks skipped; LaTeX static checks passed. Web-style and the legacy scientific-code-documenter evaluation directory have no checks.sh and were skipped. No unrelated dependencies or skills were repaired. |
| Native Ruby `YAML.safe_load` check | Frontmatter and UI metadata parsed successfully; schema/status, unique IDs, nonempty prompt/expectation fields, case kinds, and all fixture references passed for 32 designed records. This is structural validation, not model execution. |
| Skill-creator optional validator | Not rerun because PyYAML is unavailable, as confirmed by the current fixture run. Shared package checks and native YAML parsing provide the structural substitute. |
| Individual installer dry runs and refresh | The default `.agents` installation already linked correctly. The existing `.codex` copy matched the v0.1.0 source; using the same installer with its supported install-root override preserved that copy as a timestamped backup and linked only this skill. Both exact discovery targets resolve to the repository package and expose the v0.2.0 entry point. |

The all-package and all-fixture entry points include the requested focused checks; unchanged passing checks were not separately repeated. Fresh-session discovery or invocation of v0.2.0 was not observed. Installation target verification is not evidence of review quality.

Complete diff and staged-scope inspection covered 13 intended files. The focused personal-path/credential-pattern scan, Markdown file/anchor checks, `git diff --check`, and `git diff --cached --check` passed. Manual inspection found only abstract user-reported calibration observations and invented public-safe fixtures; no private manuscript content or generated evaluation artifacts were staged. Configuration data/rules, UI metadata, deterministic checker, and the historical v0.1.0 evaluation record are unchanged.

The authorized Git scope is one coherent local commit and a normal push after fetching the tracked branch; no force push, tag, GitHub Release, or remote reconfiguration is included.
