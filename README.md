# Codex skills collection

Choose a focused workflow for Codex. Each skill installs independently and carries its own runtime instructions and resources.

## Skill catalogue

| Skill | Use it for | Evidence |
| --- | --- | --- |
| [angze-code-style](skills/angze-code-style/SKILL.md) | Review scientific code and notebooks while preserving behaviour and stored state. | [Experimental](docs/evaluations/README.md#angze-code-style) |
| [angze-manuscript](skills/angze-manuscript/SKILL.md) | Draft or revise papers, Reviews and supplements. Evidence covers short passages. | [Experimental](docs/evaluations/README.md#angze-manuscript) |
| [angze-peer-reviewer](skills/angze-peer-reviewer/SKILL.md) | Stress-test a submission or audit revisions. Reviewer realism remains unverified. | [Experimental](docs/evaluations/README.md#angze-peer-reviewer) |
| [angze-plot-style](skills/angze-plot-style/SKILL.md) | Create and export scientific figures with Matplotlib. | [Fixtures](docs/evaluations/README.md#angze-plot-style) |
| [angze-repo-structure](skills/angze-repo-structure/SKILL.md) | Design layouts, trace dependencies, migrate files or prepare a reproducible export. | [Pilot](docs/evaluations/README.md#angze-repo-structure) |
| [angze-task-grader](skills/angze-task-grader/SKILL.md) | Choose an appropriate level of effort and validation for a task. | [Experimental](docs/evaluations/README.md#angze-task-grader) |
| [angze-web-style](skills/angze-web-style/SKILL.md) | Build responsive research sites, documentation and writing archives. | [Manual examples](docs/evaluations/README.md#angze-web-style) |

## Installation

### Install through Codex

Choose a catalogue name and install its individual directory. For example, ask Codex to run

```text
$skill-installer
Install https://github.com/angzeli/codex-skills/tree/main/skills/angze-plot-style
```

On the next turn, attach a table and try `$angze-plot-style Plot these data with units on both axes and export PDF and PNG.`

### Install from a local clone

With Git and Bash, preview and link a skill from the repository root.

```sh
./scripts/install_skill.sh --dry-run angze-plot-style
./scripts/install_skill.sh angze-plot-style
```

Links follow your checkout. See [Getting started](GETTING_STARTED.md) for cloning, bulk installation, backups and troubleshooting.

## Using the skills

Name the skill, provide the inputs and specify protected files or review-only limits. Check scientific changes before accepting them. For short outlines, [invoke the manuscript skill explicitly](GETTING_STARTED.md#short-outlines).

- `$angze-code-style Review this notebook without editing or running it.`
- `$angze-manuscript Revise only this Results paragraph. Preserve uncertainty and citations.`
- `$angze-peer-reviewer Audit this revision against the original requests. Do not edit the manuscript.`
- `$angze-repo-structure Audit the CLI and release paths. Give a plan only.`
- `$angze-task-grader Choose a validation scope for this parser fix.`
- `$angze-web-style Add responsive Day and Night themes to this portfolio.`

## Repository layout

```text
.
├── skills/<name>/          Installable runtime
│   ├── SKILL.md            Entry point
│   └── agents/openai.yaml  Codex metadata when provided
├── evals/<name>/           Prompts, fixtures and suite instructions
├── scripts/                Collection commands
└── docs/
    ├── evaluations/        Evidence index and versioned studies
    └── releases/           Release records
```

## Validation and evaluation

Run `./scripts/list_skills.sh` to list entries and `./scripts/check_all_skills.sh` to validate packages and their matching suites. See the [evaluation guide](evals/README.md) for fixture commands and prerequisites. The [evidence index](docs/evaluations/README.md) distinguishes checks, measured results and open questions.

## Contributing

Follow the [addition checklist](CONTRIBUTING.md#add-a-skill) and [runtime conventions](skills/README.md). See [changes](CHANGELOG.md) and [release records](docs/releases/) for version history.

## Licence

[MIT License](LICENSE)

## Author

Angze Li
