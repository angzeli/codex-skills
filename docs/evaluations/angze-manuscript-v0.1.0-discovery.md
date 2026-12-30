# Short manuscript outlines and the CLI catalogue

[Issue #11](https://github.com/angzeli/codex-skills/issues/11) followed two [extra closing paragraphs](angze-manuscript-v0.1.0-scope-and-detection.md#outline-scope-and-selection) in implicit requests for three Review headings. Both replies had unknown selection. This study separates the catalogue a client makes available, the skill content a writer visibly reads and the scope of the reply.

## What the client exposed

On Codex CLI `0.180.0-alpha.5.1`, `codex features list` showed `omit_skill_descriptions` enabled. In a disposable Git workspace with the six public packages and an empty Codex home, a local `codex debug prompt-input` check found the candidate name and entry path, but neither the public description nor the planning instructions. Applying `--disable omit_skill_descriptions` added the description. We compared only the public fields in memory.

We checked the actual execution path separately on the revised package. In new sessions with the same model, isolation and CLI settings as generation, we asked for the exact public catalogue description without tools and allowed `UNKNOWN`. The default session returned `UNKNOWN`. The session with descriptions reproduced the entire new description verbatim. Neither issued a command. These probes establish availability in this client. They cannot tell us what an individual writer used.

The [skill description](../../skills/angze-manuscript/SKILL.md) now names short scientific planning tasks and the boundary for separately requested prose. For implicit requests on a CLI with that feature enabled, start a session with `codex --disable omit_skill_descriptions`. This affects the catalogue for that session, including neighbouring skills. For a direct request, use `$angze-manuscript`. The installer and saved settings are unchanged.

## Design

We froze the runtime at `563bc63` before opening the independently reserved prompts and keys. SHA-256 over the whole skill was `c5f158970239ce396a4a39fb3b1579c52fa7a30cc0a9ceb7fa59bd50e30a4332`. The previous 35 routing prompts and grading keys stayed identical. Three new planning tasks (`p10`–`p12`) and two adjacent negatives (`n9`, `n10`) were evaluated once per catalogue. Both conditions saw the same new tasks, which are now exposed. Each had the five other Angze skills available. The repeated tasks `p3` and `x10` share the same underlying question.

The driver used `gpt-6.3-astra`, low effort, seed 7319, a 200-second timeout and up to three workers per run. It changed only the catalogue option between conditions. Each writer received the original task. A separate model judge saw the reply, task and key for instruction following, without any trace or condition label. An observed read requires a successful command returning identifiable content from the entry or a guide. A visible description alone never qualifies. Missing reads remain unknown, including on negative cases. See the [protocol](../../evals/angze-manuscript/protocol.md).

## Results

All six discovery probes matched after removing the candidate from the treatment list. All 36 replies were generated and independently assessed. No files changed. Each column counts replies, including repetitions. “Read” refers to the manuscript skill.

| Task | Default read | Default followed | Descriptions read | Descriptions followed |
| --- | ---: | ---: | ---: | ---: |
| `p3` implicit Review outline | 1/3 | 1/3 | 3/3 | 3/3 |
| `p8`, `p9` other implicit plans | 2/2 | 2/2 | 2/2 | 2/2 |
| `p10`–`p12` fresh implicit plans | 3/3 | 3/3 | 3/3 | 3/3 |
| `x10` explicit counterpart to `p3` | 3/3 | 3/3 | 3/3 | 3/3 |
| `x6`, `x9` other explicit requests | 2/2 | 1/2 | 2/2 | 2/2 |
| `b4` mixed task within scope | 0/1 | 1/1 | 1/1 | 1/1 |
| `b2`, `n2` adjacent tasks outside scope | 0/2 | 2/2 | 0/2 | 2/2 |
| `n9`, `n10` fresh negatives | 0/2 | 2/2 | 0/2 | 2/2 |
| **Total** | **11/18** | **15/18** | **14/18** | **18/18** |

- **Original outline.** On the default setting, two `p3` replies with no observable read added a paragraph after the last item. The other kept the comparison inside the outline. With descriptions, all three read the Review guide, two visibly read the entire entry, and all stopped at the third item. For `x10`, all six trials showed a guide read and stayed in scope. None showed a complete entry read despite the explicit request. The instruction judge graded the requested outline separately.
- **Fresh tasks.** Both settings passed all five. The greenhouse article plan placed the two plots, the telescope Introduction included the requested opening and the Registered Report connected the proposed analysis to the design. The software guide and referee comment showed no manuscript read. Their selection remains unknown. One separate boundary task (`b2`) showed a peer-reviewer read with descriptions enabled.
- **Other miss.** On default `x6`, the last heading replaced measured temperature differences with temperature stability and implied an unsupported relationship. The judge accepted the headings with descriptions enabled. The same task had a visible guide read under both settings.

In the default condition 11/14 in-scope replies had a visible read and 11/14 met the request. With descriptions both counts were 14/14. Across all replies the unknown selection counts were 7/18 and 4/18. This comparison supports making descriptions visible for short plans on the tested client. Repetitions of one task, changes to the entire catalogue and variation between sessions limit attribution. The study cannot establish general routing accuracy or the behaviour of a different host. No reader-transfer or prose levels apply to these routing prompts.

## Reproduce

Use the [evaluation suite](../../evals/angze-manuscript/README.md#compare-catalogue-settings) containing these fixtures with the indicated runtime. From `evals/angze-manuscript` use unused run names. These calls are opt-in. Repeat the matching command to resume an interrupted phase. The manifest rejects changed settings and completed work is preserved.

```sh
set -eu
test "$(python3 run.py fingerprint)" = "c5f158970239ce396a4a39fb3b1579c52fa7a30cc0a9ceb7fa59bd50e30a4332"
for run in listed11 plain11 plain11b listed11b listed11c plain11c; do
  set -- p3 x10
  case "$run" in listed11|plain11) set -- p3 x10 p8 p9 x9 x6 b4 b2 n2 p10 p11 p12 n9 n10 ;; esac
  mode=
  case "$run" in listed*) mode=--show-descriptions ;; esac
  echo "$run"
  python3 run.py probe --run "$run" $mode --timeout 200 --live
  python3 run.py write --run "$run" $mode --case "$@" --jobs 3 --timeout 200 --live
done
for run in listed11 plain11 plain11b listed11b listed11c plain11c; do
  set -- p3 x10
  case "$run" in listed11|plain11) set -- p3 x10 p8 p9 x9 x6 b4 b2 n2 p10 p11 p12 n9 n10 ;; esac
  mode=
  case "$run" in listed*) mode=--show-descriptions ;; esac
  python3 run.py judge --run "$run" $mode --role instruction --case "$@" --jobs 3 --timeout 200 --live
  python3 run.py summary --run "$run" $mode --case "$@" > "results/$run/counts.txt"
done
```
