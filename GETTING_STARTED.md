# Getting started

This guide shows how to install and use the `angze-code-style` skill in Codex. The skill helps review, document, and prune scientific code or Jupyter notebooks while preserving explicit scientific, data, interface, execution-state, and artifact contracts.

## What you need

- Codex Desktop, the Codex CLI, or the Codex IDE extension
- Access to this GitHub repository

If the repository is private, make sure your GitHub account or local Git setup can access it before installing.

## Install with Codex

Open a new Codex task and paste this prompt:

```text
$skill-installer
Install https://github.com/angzeli/codex-skills/tree/main/skills/angze-code-style
```

The skill should be available on your next turn. If it does not appear, start a new task or restart Codex.

## Try the skill

For a review that does not modify files:

```text
$angze-code-style
Review this file for readability and documentation quality. Do not modify it.
```

For focused documentation and readability improvements:

```text
$angze-code-style
Apply only high-confidence documentation and readability improvements to this file. Preserve calculations, public interfaces, file formats, and numerical behavior.
```

Attach the file, open its repository in Codex, or name the file path in the prompt. Codex may also select the skill automatically when a request clearly matches its purpose.

For a conservative notebook review:

```text
$angze-code-style
Review this notebook's role, scientific and data contracts, execution state, outputs, and documentation risks. Do not modify or execute it.
```

For an authorized notebook documentation edit, name the permitted cells or source fields and the protected state. The skill does not execute notebooks, clear outputs, add or reorder cells, or normalize notebook JSON by default.

Always review scientific edits before accepting them. The skill preserves behavior by design, but it cannot independently confirm undocumented scientific meaning, general notebook equivalence, stored-output validity, or every environment-specific interaction.

## Manual installation from a clone

This alternative is useful for contributors or anyone who wants updates in a local clone to become available immediately. It requires Git and a Bash-compatible shell.

```sh
git clone https://github.com/angzeli/codex-skills.git
cd codex-skills
./scripts/install_skill.sh angze-code-style
```

The script validates the skill and links it into `$HOME/.agents/skills`. Start a new Codex task after the first installation. To update later, pull the latest repository changes; the link will continue to use the checked-out skill.

To preview or install all packages, run these commands from the clone.

```sh
./scripts/install_all_skills.sh --dry-run
./scripts/install_all_skills.sh
```

The installers require Bash and standard shell utilities. Keep the clone in place. The default destination is `$HOME/.agents/skills/`. To try a separate destination, set `CODEX_SKILLS_INSTALL_ROOT` to a directory outside the clone’s `skills/` and `evals/` trees. Bulk installation checks every candidate before writing. A later filesystem error can still leave some packages installed.

A correct link is reused. A conflicting file, directory or link moves to a timestamped backup. If linking fails, the installer attempts to restore the original when the destination is free. If recovery fails, inspect both reported paths. Keep the backup and any new object separate until you have identified them. Retry after resolving the conflict.

## Short outlines

For a short outline, name the skill directly.

```text
Use $angze-manuscript and read its full instructions before responding.
Outline a Review comparing water use per farm and per tonne of produce. Give two headings and one sentence under each.
```

If `codex features list` shows `omit_skill_descriptions` enabled, you can start a single CLI session with `codex --disable omit_skill_descriptions`. This exposes descriptions alongside skill names for implicit requests and leaves saved settings unchanged. See the [English discovery comparison](docs/evaluations/angze-manuscript-v0.1.0-discovery.md).

## Troubleshooting

- **The skill is not listed:** Start a new task or restart Codex after installation.
- **GitHub access fails:** Confirm that you can open or clone the repository, especially if it is private.
- **The manual installer will not run:** From the repository root, try `bash ./scripts/install_skill.sh angze-code-style`.
- **You only want feedback:** Include `Do not modify files` in the prompt.

For maintainer commands, validation details, and evaluation status, see the main [README](README.md).
