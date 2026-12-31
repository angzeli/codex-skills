# Web style manual evaluation

Each case contains two static sites. Compare the baseline with the version
produced using [angze-web-style](../../skills/angze-web-style/SKILL.md).
Open the two local `index.html` files side by side in a browser. Keep the
CSS, JavaScript and other pages in their original directories.

| Case | Pages to open | Task to repeat in both versions |
| --- | --- | --- |
| Moleculum documentation | [Baseline](case-1-scientific-documentation/baseline/index.html) · [Skill](case-1-scientific-documentation/angze-web-style/index.html) | Find the installation section and check whether its commands remain readable on a narrow screen. |
| Mira Vale archive | [Baseline](case-2-personal-archive/baseline/index.html) · [Skill](case-2-personal-archive/angze-web-style/index.html) | Find a 2026 essay in the archive, open it and navigate back to the archive. |
| TesseraChem landing page | [Baseline](case-3-computational-landing/baseline/index.html) · [Skill](case-3-computational-landing/angze-web-style/index.html) | Locate the capabilities and follow the workflow using the page navigation. |

Use the same browser, zoom and viewport width for each pair. Repeat at desktop
and phone widths, try both themes and navigate with the keyboard. Record the
page, width and theme for any clipping, lost focus or navigation problem.
Keep observed failures separate from visual preferences.

## Frozen baselines

The [documentation](case-1-scientific-documentation/baseline_freeze.json),
[archive](case-2-personal-archive/baseline_freeze.json) and
[landing page](case-3-computational-landing/baseline_freeze.json) records
identify the baseline files frozen before the treatment skill was read.
Resolve each `files_sha256` path from the directory containing that record.
A matching digest establishes the identity of that baseline file only.
The records describe prior skill exposure by the coordinator. They do not
certify the treatment files, reproduce model generation or measure usability.

This suite is manual. A skip from the collection fixture runner is expected.
