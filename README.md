# Codex skills collection

A collection of independently installable Codex skills for scientific code, manuscript writing and peer review, plotting, web design, and task execution. Each skill defines a focused workflow and carries its own instructions and supporting resources.

This repository is the source of truth for the collection. Start with the catalogue below, install the skills relevant to your work, and use each skill's `SKILL.md` for its full scope and conventions.

## Skill catalogue

| Skill | Use it for | Scope |
| --- | --- | --- |
| [angze-code-style](skills/angze-code-style/SKILL.md) | Reviewing, documenting, pruning, and improving the readability of scientific code and Jupyter notebooks | Preserve calculations, data and interface contracts, and notebook execution state; ground scientific explanations in available evidence. |
| [angze-manuscript](skills/angze-manuscript/SKILL.md) | Drafting, diagnosing and revising scientific papers, Reviews and supplementary information | Experimental v0.2.0 candidate for whole papers and linked supplements. The [pilot](docs/evaluations/angze-manuscript-v0.2.0.md), [follow-up](docs/evaluations/angze-manuscript-v0.2.0-followup.md), [third pilot](docs/evaluations/angze-manuscript-v0.2.0-confirmation.md), [fourth pilot](docs/evaluations/angze-manuscript-v0.2.0-membership.md), [fifth pilot](docs/evaluations/angze-manuscript-v0.2.0-support.md) and [sixth pilot](docs/evaluations/angze-manuscript-v0.2.0-dependencies.md) support keeping v0.1.0 in use during calibration. The [English suite](evals/angze-manuscript/) includes 40 routing prompts and 119 writing cases. See [reader quotations](docs/evaluations/angze-manuscript-v0.1.0-support.md), [delay explanations](docs/evaluations/angze-manuscript-v0.1.0-delay.md), [counts and rates](docs/evaluations/angze-manuscript-v0.1.0-rates.md), [outline discovery](docs/evaluations/angze-manuscript-v0.1.0-discovery.md), [revision and detection](docs/evaluations/angze-manuscript-v0.1.0-economy.md), [reader transfer](docs/evaluations/angze-manuscript-v0.1.0-transfer.md), [observation order](docs/evaluations/angze-manuscript-v0.1.0-onset.md), [first crossings](docs/evaluations/angze-manuscript-v0.1.0-bounds.md), [sampled sequences](docs/evaluations/angze-manuscript-v0.1.0-sequence.md) and [measured endpoints](docs/evaluations/angze-manuscript-v0.1.0-endpoints.md). |
| [angze-peer-reviewer](skills/angze-peer-reviewer/SKILL.md) | Configurable scientific manuscript review, submission stress testing, revision audits, and panel simulation | Experimental v0.2.0 calibration; grounded, fair concerns with separate diagnostic scope, revision budget, and execution authorization. Limited real-manuscript calibration; A/B testing deferred and reviewer realism unvalidated. |
| [angze-plot-style](skills/angze-plot-style/SKILL.md) | Creating, restyling, reviewing, and exporting Matplotlib scientific figures | Apply Angze's plotting conventions to ordinary figures, manuscript outputs, and compact diagnostics using self-contained plotting code. |
| [angze-task-grader](skills/angze-task-grader/SKILL.md) | Choosing an appropriate level of effort before a codebase or scientific-computing task | Match inspection, implementation, validation, and review to the task's scope and risk. |
| [angze-web-style](skills/angze-web-style/SKILL.md) | Building and refining research sites, technical documentation, portfolios, and writing archives | Apply Angze's web design conventions, including responsive layouts and Day/Night themes, while respecting the site's purpose and structure. |

Skills can be used individually or together. For example, `angze-task-grader` can guide how much work a task needs while `angze-code-style` governs preservation and documentation. Each skill's instructions define its boundaries; the collection does not require installing every skill.

## Installation

### Install through Codex

Ask Codex to install a skill from its GitHub directory. For example:

```text
$skill-installer
Install https://github.com/angzeli/codex-skills/tree/main/skills/angze-plot-style
```

Replace `angze-plot-style` with any name from the catalogue. Install the individual `skills/<name>/` directory. The repository root contains collection documentation and tooling and is not itself a skill.

The installed skill should be available on your next turn. If it does not appear, start a new task or restart Codex. For a more detailed walkthrough using `angze-code-style`, see [Getting started](GETTING_STARTED.md).

### Install from a local clone

Use this option when you want runtime skills to follow the contents of a local checkout. It requires Git and a Bash-compatible shell.

```sh
git clone https://github.com/angzeli/codex-skills.git
cd codex-skills
./scripts/list_skills.sh

# Preview and install one skill.
./scripts/install_skill.sh --dry-run angze-plot-style
./scripts/install_skill.sh angze-plot-style
```

To install the whole collection:

```sh
./scripts/install_all_skills.sh --dry-run
./scripts/install_all_skills.sh
```

The shared installers validate each skill and create one symbolic link per skill under `$HOME/.agents/skills/`. They locate the repository dynamically. An existing conflicting installation is preserved as a timestamped backup before the link is created. Set `CODEX_SKILLS_INSTALL_ROOT` to use a different installation directory.

Keep the clone in place: the links refer to its skill directories, and updates to those directories become the runtime contents. Start a new Codex task after the first installation.

## Using the skills

Name a skill explicitly with `$<skill-name>` and describe the task, relevant files, and constraints. Codex may also select a skill when the request matches its description.

**Scientific code review**

```text
$angze-code-style
Review this notebook's documentation and scientific contracts. Do not modify or execute it.
```

**Scientific manuscript revision**

```text
$angze-manuscript
Revise only the Results paragraph below. Explain which comparison isolates the effect, keep the uncertainty and citations, and return manuscript text only.
```

For a short outline, name the skill directly. If `codex features list` shows `omit_skill_descriptions` enabled, you can also start a single CLI session with `codex --disable omit_skill_descriptions`. This exposes skill descriptions alongside names for implicit requests. It leaves saved settings unchanged. See the [English comparison](docs/evaluations/angze-manuscript-v0.1.0-discovery.md).

```text
Use $angze-manuscript and read its full instructions before responding.
Outline a Review comparing water use per farm and per tonne of produce. Give two headings and one sentence under each.
```

**Scientific plotting**

```text
$angze-plot-style
Create a manuscript figure from this table. Label the axes with units and export PDF and PNG versions.
```

**Task execution**

```text
$angze-task-grader
Fix this parser bug. Choose inspection and validation appropriate to the risk and keep the change focused.
```

**Web design**

```text
$angze-web-style
Update this research website to match Angze's design conventions, with responsive layouts and Day/Night themes.
```

Provide the data, files, or repository context each request needs. State review-only instructions, protected outputs, and other constraints explicitly. Review generated work before accepting it, especially where scientific meaning or stored analysis state is involved.

## Repository layout

```text
skills/<name>/           Independently installable runtime package
  SKILL.md              Entry point, scope, and workflow
  ...                   Supporting resources required by that skill
evals/<name>/            Matching prompts, fixtures, rubrics, and evaluation records
scripts/                 Shared discovery, validation, fixture, and installation tools
docs/                    Evaluation summaries and release documentation
GETTING_STARTED.md       Installation walkthrough using angze-code-style
CONTRIBUTING.md          Contribution workflow and required checks
CHANGELOG.md             Recorded changes across the collection
```

Runtime resources stay with their skill. Evaluation material and collection tooling stay outside runtime packages. See the [runtime directory conventions](skills/README.md) and [evaluation guide](evals/README.md) for details.

## Validation and evaluation

Run shared commands from the repository root:

```sh
# Validate all skill packages, including frontmatter and local references.
./scripts/check_all_skills.sh

# Validate one package and run its available fixture checks.
./scripts/check_skill.sh angze-plot-style
./scripts/run_fixture_checks.sh angze-plot-style

# Run all available fixture suites.
./scripts/run_fixture_checks.sh
```

Replace `angze-plot-style` with the skill being changed. Structural checks establish package consistency; they do not establish usefulness or scientific correctness. Fixture checks and recorded evaluations provide evidence only for the cases and runtime versions they cover.

Evaluation material is maintained separately for [code style](evals/angze-code-style/), [manuscript writing](evals/angze-manuscript/), [peer review](evals/angze-peer-reviewer/), [plot style](evals/angze-plot-style/), [task grading](evals/angze-task-grader/), and [web style](evals/angze-web-style/). Consult [evaluation summaries](docs/evaluations/), [release records](docs/releases/), and the [changelog](CHANGELOG.md) for version-specific results and limitations.

## Contributing

To add a skill, create `skills/<name>/SKILL.md` with a kebab-case directory name and matching frontmatter `name`. Include only resources needed at runtime, place evaluation material under `evals/<name>/`, and reuse the collection's shared scripts. Update this catalogue and the changelog as part of the contribution.

Use synthetic, public-safe fixtures and examples. Check changes for credentials, personal paths, private research, and publication rights before sharing them. Follow [CONTRIBUTING.md](CONTRIBUTING.md) for the complete workflow and required validation.

## Licence

This collection is available under the [MIT License](LICENSE).

## Author

Angze Li
