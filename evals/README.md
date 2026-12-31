# Skill evaluations

Use a one-to-one convention: `skills/<name>/` corresponds to `evals/<name>/`.

Evaluation material remains separate so runtime installations contain only the instructions and resources Codex needs while using a skill. A useful suite contains:

- a prompt matrix covering positive implicit triggers, explicit invocation, negative prompts, and boundary cases;
- synthetic fixtures that expose the behavior the skill should improve without including private or proprietary content;
- executable behavior-preservation or artifact-validation checks where practical;
- a manual scoring rubric for properties that scripts cannot judge reliably;
- controlled A/B instructions using identical starting commits, models, prompts, and fresh sessions;
- result-recording templates for diffs, validation logs, scores, trigger outcomes, strengths, and regressions.

Generated evaluation runs belong under `evals/<name>/results/` and are ignored by default except for committed directory markers and templates.

Each suite may provide `evals/<name>/checks.sh`. Run one suite with `./scripts/run_fixture_checks.sh <name>` or all available suites with `./scripts/run_fixture_checks.sh`. Manual suites report a skip. CI uses `./scripts/run_fixture_checks.sh --require-checks <name>` for each selected suite so a missing checker fails the job.

## Running checks

Use Bash and Python 3.11 or 3.12 to match CI. See the [evidence index](../docs/evaluations/README.md) for each suite and the original reports. CI runs the code, manuscript, peer review, repository structure and task grading checks offline. Peer review reports a skip for its optional YAML checks when PyYAML is unavailable. The plot suite requires Matplotlib and reports an error if missing. Web style has manual examples only.

For a local run with separate interpreters, set `ANGZE_PLOT_STYLE_PYTHON` or `ANGZE_PEER_REVIEWER_PYTHON` to the appropriate Python executable. If the code suite reports changed non-appendix text despite successful compilation, compare the Ghostscript version with [issue #4](https://github.com/angzeli/codex-skills/issues/4). Retain the failed result.
