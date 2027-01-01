---
name: angze-repo-structure
description: Design, audit or migrate repository layouts by tracing artifact ownership and cross-file dependencies. Plan and test reproducible public exports. Exclude isolated import fixes, README edits and directory explanations unless repository design is requested.
---

# Repository structure

Start with what someone needs to find, run or reproduce. Keep a working layout when a move buys only visual consistency. Directory count is a poor measure of maintenance cost.

## Choose the scope

- **Design** a minimal layout for a new project. Give first commands, owners and specific triggers for growth.
- **Audit or plan** in read-only mode. Trace the current workflows and rank findings by consequence and evidence. Leave no persistent edits. Run potentially mutating checks only in disposable copies.
- **Migrate** only the authorised paths and behaviours. Honour no-move and no-edit constraints even on mixed tasks. An assessment grants no migration authority.
- **Prepare a public package** by identifying the smallest redistributable set that supports the promised results. Stage only when authorised. Replay in isolation. Publishing and visibility changes require separate instructions.

Handle layout and dependencies here. Separate requests for code style, prose, scientific verification, peer review, legal judgment, routine Git operations or effort planning keep their own scope.

## Trace before deciding

1. Identify project type, audiences, external contracts and up to three priority workflows. Inspect tracked paths and relevant untracked or ignored state. Check ownership, worktrees, generated or vendored assets, symlinks, submodules and external consumers where material. Avoid collecting unrelated files.
2. For each consequential artifact identify the authoritative copy, producer, consumers, lifecycle, audience and regeneration route. Record only decision-relevant facts. Separate observed uses, documented promises, plausible uses and unknowns. An unimported script may be a CLI, build hook or manual step. Zero search hits cannot establish safe deletion.
3. Follow each entry point through inputs to outputs. Locate the failure, duplicated authority, extra maintenance step or reader detour. Compare keeping the layout, repairing a consumer locally and changing a boundary. Say who benefits, which dependency changes, what stays stable, how to check it and when to leave it alone.
4. For broad changes show a short target tree and a source-to-destination map marking keep, move, generate, exclude or unresolved. For small repairs give just the decision and evidence.

## Carry out authorised work

Record baseline behaviour and existing failures. Move coupled references together in reversible batches, preserving history where possible. Protect bytes, case, executable modes and links. Plan for spaces, collisions, case-only renames, empty destinations and generated outputs. Keep a rollback route scoped to your changes. Avoid unrelated formatting, upgrades and speculative deletions.

Replay promised workflows from a clean checkout or isolated copy, including another working directory when supported. Compare public paths, outputs or protected hashes, stale references, missing assets and package contents. Report observed passes separately from inspection, skips and missing evidence. Repeat the audit and stop when further moves have no demonstrated benefit.

## Read as needed

- Choosing boundaries or sharing code across projects → [Layout and ownership](references/layout-and-ownership.md)
- Tracing consumers, changing paths or planning rollback → [Path contracts and migration](references/path-contracts-and-migration.md)
- Handling research artifacts or preparing an export → [Research and releases](references/research-and-releases.md)
- Shortening a reader's route to commands or evidence → [Documentation and discovery](references/documentation-and-discovery.md)
- Comparing tempting restructures against narrower repairs → [Worked examples](references/worked-examples.md)
