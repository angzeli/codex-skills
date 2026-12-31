# Applying the repository structure skill to this collection

This practical application began after the [synthetic pilot](angze-repo-structure-pilot.md).
The skill was committed at `821d82b7a9fae67447bd2dc05aa289daac43d4e5`
with Git runtime tree `d26ce8b627d15e6829166801ad24a60c4536418e`.
The upstream baseline was `e85e0d934dce42394096a65310539c878440d98b`.

## Initial read-only audit

A fresh context received the committed entry path and the newcomer,
contributor and evaluator tasks without the supplied findings. It read the
layout, path and documentation guides directly. Native selection was not
tested. It ran collection validation (seven packages passed) and inspected
the remaining routes without installing or running suites.

- Newcomers encountered ten manuscript reports before the install command.
  Preserve independent URLs and use one summary route per package.
- Contributors could miss an incomplete sibling because validation reused a
  filtered listing. The suite runner discovered its inputs independently.
- Evaluators saw six suite links for seven packages. The pilot lacked a
  backlink, manual web examples lacked a clear status and the plot suite
  needed Matplotlib.

The audit supported keeping both direct-child layouts. It did not identify
the backup failure or independently establish manuscript study statistics.

## Reproduction and decisions

The coordinator used synthetic copies of the unchanged baseline scripts.
One valid package plus an incomplete sibling returned 0 for the collection
and 1 for the single invalid package. A process-local failing backup move
returned 0 from the installer, reported success and left a nested link in
the old directory. Both reproductions returned 1 after repair and the
failed backup left no nested link. The [command regressions](../../scripts/test_collection.py)
also cover link failure, recovery conflicts and paths containing spaces.

Keep the listing for installation discovery. Validate candidate names and
pairs before bulk installation. Keep public command names and one link per
skill. The evidence index lives beside the original reports, with the
[evaluation guide](../../evals/README.md) pointing to it. The reports and
runtime packages remain in place. No finding required moving a package or
changing the writing assessment.

## Independent verification

A separate reviewer followed the revised routes and tested disposable copies.
The reviewer confirmed the incomplete sibling blocked writes and a failed link
restored a dangling link. Three additional probes exposed gaps.

- An installation root pointing to the source directory could displace the
  runtime. The installer now rejects that directory and aliases to it.
- An evaluation directory symlink could pass pairing but escape bulk discovery.
  Direct-child directory links in the collection now fail validation. This
  leaves ordinary installation symlinks outside the collection unaffected.
- Swapping two valid evidence anchors escaped set comparison. The navigation
  test now checks the association in catalogue order. A deliberate swap failed.

The coordinator replayed these checks separately. The reviewer used disposable
copies and direct runtime access. This does not measure native skill selection
or the experience of first-time human users.

## Local checks

On macOS Bash 3.2, the original six packages and five release tests passed.
The default Python 3.14 environment lacked Matplotlib and PyYAML. Plotting
failed there and peer-review YAML checks skipped. System Python 3.9 ran
the YAML checks but raised seven plotting errors on unsupported strict zip.
Ghostscript 10.08.1 reproduced [issue #4](https://github.com/angzeli/codex-skills/issues/4)
on non-appendix visible text. Compilation and both static checks passed.
Changing only Ghostscript to 10.00.0 passed both LaTeX contracts.

With Python 3.12, Matplotlib 3.11.2, PyYAML 6.0.5 and Ghostscript 10.00.0,
all seven packages, six executable suites and 24 collection tests passed.
The web examples remained manual and ShellCheck was unavailable. The
pinned release command passed. Isolated install previews, repeated
installation, bulk installation and outside-checkout invocation succeeded.
Hosted CI was not run.
