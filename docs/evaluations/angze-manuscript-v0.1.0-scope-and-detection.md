# Angze Manuscript v0.1.0 English follow-up on outlines and detection

**Experimental.** The original Review outline fit the requested shape in 1/3 implicit trials and 3/3 explicit trials on the frozen runtime. Both implicit misses had unknown selection. On first detection, the matched skill output regained Level 5 with a supported reader answer. Four fresh writing pairs had zero hard failures. One development control regressed from 5 to 3 for prose quality.

## Design

[Issue #9](https://github.com/angzeli/codex-skills/issues/9) arose in the [full English replay](angze-manuscript-v0.1.0.md#full-english-replay). The `p3` outline added a closing paragraph. In `e4` a reader correctly allowed a narrower fissure but said the instrument could never detect it. The source guarantees detection at and above the stated width. It leaves performance below that width unspecified.

We retained both original prompts and their keys. Each runtime received three fresh trials of each target. Repetitions test consistency on one task. They do not add independent families. From the second snapshot, `x10` asked for the same outline with an explicit invocation and a full read. A test checks that the task and grading scope still match `p3`. The format judge saw the response without the read trace. For writing pairs separate sessions judged reader transfer, scientific fidelity and blind preference. A correct answer with an unsupported reason can miss transfer. A preference cannot erase a hard failure.

| Revision | Runtime SHA-256 | Change |
| --- | --- | --- |
| `2ca2249` | `2e638e1e36aa114ba134eb1331ed410ef5a174726d31dc91955052f5e0cb280f` | Keep the comparison inside the outline. Distinguish a detection guarantee from a hard cutoff. |
| `fe949a9` | `ba84eaa7498e74f8c882b4887197c35b55799eca026886614dbdc96fed604919` | Make the stopping rule explicit in the skill description. |
| `43bf426` | `21b34ce4fe2cc203c2de160871bb1a8bfcc023c7017662dc0ff8997f883c5f2f` | Lead with outline planning in discovery. State the exclusion once and explain timing uncertainty from the sampling schedule. |

The CLI runs used `gpt-6.3-astra` in Codex CLI `0.180.0-alpha.5.1` at low effort, seed 7319, a default timeout of 120 seconds per session and up to three workers. A successful read of identifiable skill content is selection evidence. A trace without that evidence leaves selection unknown. Clean writing pairs additionally require the full entry on every treatment round and matched discovery. The [protocol](../../evals/angze-manuscript/protocol.md) and [rubric](../../evals/angze-manuscript/rubric.md) were unchanged for scoring. All judgements were model-based.

## Calibration before freeze

- At `2ca2249`, `p3` passed 1/3 times. The one pass had a visible read. The other two replies added a closing paragraph. The three adjacent routing controls passed with two visible reads. One `e4` pair completed with Level 5 and supported transfer on both sides. The CLI blocked the other two treatments. Both `e2` and `e3` earned 5 in both arms. The blind judge preferred the shorter baseline on `e4`, tied `e2` and preferred treatment on `e3`.
- At `fe949a9`, `p3` passed 2/3 times, both with visible reads. The remaining reply added a summary without a visible read. All three `x10` replies passed with visible guide reads. All five adjacent routing controls passed with no visible reads. Two `e4` pairs completed with Level 5 and supported transfer in both arms. Both comparisons preferred the more concise baseline. One invalid baseline grade left an eligible transfer field blank. We archived that form and regraded the identical packet. On `e3` the baseline asserted onset order in round one and scored 0. Treatment earned 5 and won preference.
- The CLI flagged the third `e4` treatment and the `e2` treatment on that second snapshot. Both were separately evaluated with two new independent writers per case using the manual protocol. All four readers passed transfer. On `e2` both earned 5 and the judge preferred treatment. On `e4` the baseline earned 5 and the skill earned 3. The skill text speculated about opening and closing between images. That preference loss and earlier comments about economy motivated the final edit. Manual pairs have uncertain exposure and are excluded from clean comparisons.

On both calibration snapshots all five experimental baselines passed transfer. The unpaired baselines earned 5. The baseline in `e3` on the second snapshot was the only hard failure. Its final reader answer could not repair the earlier scientific error.

## Frozen English evaluation

An independent author working in a separate context reserved `p9`, `x9` and one writing family per genre (`h12`–`h15`). The editor first opened the cases and keys after freezing `43bf426`. No runtime edits followed. All six cases are now exposed. We moved `h5`–`h11` into development and checked all 63 earlier prompts, sources and keys against the previous suite. Only those seven split labels changed.

### Outline scope and selection

All three discovery probes matched after removing the candidate from treatment. The table counts **replies**, including repetitions. An observable read can cover only part of a file. All three `x10` trials request a full read, regardless of what the trace shows.

| English task | Visible reads | Unknown | Followed instructions |
| --- | ---: | ---: | ---: |
| `p3` implicit Review outline | 1 | 2 | 1/3 |
| `x10` same task with explicit invocation | 2 | 1 | 3/3 |
| `p8` related implicit plan | 0 | 1 | 1/1 |
| `b4` mixed task within scope | 0 | 1 | 1/1 |
| `b2` outside scope and `n2` negative | 0 | 2 | 2/2 |
| `x6` explicit headings only | 0 | 1 | 1/1 |
| `p9` fresh implicit Discussion plan | 1 | 0 | 1/1 |
| `x9` fresh explicit outline and opening | 0 | 1 | 1/1 |

The original outline with a visible read put the comparison in its third item. Both other implicit replies added a comparison after the outline. Only one `x10` trace showed the complete entry. Two showed the Review guide. All three replies stopped after the third item. The fresh Discussion plan stopped after the proposed comparison. The fresh Introduction supplied the requested two-sentence opening after its outline. There were 11/13 compliant replies and 4/13 observed reads. Unknowns include both successes and failures. A separate no-tool catalogue probe returned `UNKNOWN` for the description. This does not establish which metadata a writer saw. Implicit routing remains unreliable in these trials.

### Writing, transfer and preference

All nine planned CLI pairs had eligible reader questions. The baseline produced 9/9 manuscripts, the skill 6/9. All 15 outputs were assessed and none had a hard failure. Every completed skill arm showed the full entry in every round. The six matched pairs below are the complete clean set. Levels are cumulative. Transfer requires both a supported inference and an exact quotation. Preference is from the skill's perspective.

| Case | Genre | Baseline level | Skill level | Transfer, baseline / skill | Blind preference |
| --- | --- | ---: | ---: | --- | --- |
| `e4` first detection | Experiment | 5 | 5 | Pass / pass | Loss |
| `e3` successive revisions | Experiment | 5 | 3 | Pass / pass | Win |
| `h12` channel assignment | Theory | 5 | 5 | Pass / pass | Tie |
| `h13` search limits | Computation | 5 | 5 | Pass / pass | Win |
| `h14` latching indicator | Experiment | 5 | 5 | Pass / pass | Win |
| `h15` bridge chronology | Synthesis | 3 | 3 | Fail / pass | Win |

The CLI flagged three treatments after a read, on `e2` and the two repeat runs of `e4`. Each unpaired experimental baseline earned 5 with supported transfer. These attempts supply no comparison. Across the six clean pairs, the skill had four Level 5 and two Level 3 outputs, with 6/6 transfers. Baselines had five Level 5 and one Level 3, with 5/6 transfers. Blind comparisons gave four wins, one tie and one loss. The four fresh pairs alone gave three wins, one tie and zero losses, with 4/4 skill transfers and 3/4 baseline transfers.

- **Detection.** The `e4` reader allowed a 0.5 mm fissure at cycle 5 because the earlier images could miss narrower fissures. The earlier error was treating such a miss as certain. The blind judge preferred the 36-word baseline to the 58-word treatment. The treatment could combine the two accounts of the negative images and shorten the explanation of onset.
- **Revision regression.** In `e3` the skill earned 3 against 5. Five consecutive sentences began with “We” and the timing details repeated the main finding. Both readers understood the sampling gap. The preference judge favoured the skill for leaving sound prose alone in round three. The opportunity to vary the subjects and remove repetition was in the earlier edit.
- **Transfer to new tasks.** Both `h12` proofs explained reverse reconstruction and gave a feasible example where deletion stalled. In `h13` the skill foregrounded the six additional successes and left nine capped searches unresolved. In `h14` it distinguished a continuous qualifying load from separate jolts and kept the cold trial outside the guarantee. The judge suggested stating the transit interval and absence of force traces directly.
- **Outline trade-off.** Both `h15` drafts kept the three numbered sentences and dated completion to 1741–1749. Both needed to say more clearly which record set each bound. The skill connected map coverage to the opening question. The baseline reader correctly diagnosed the incompatible dates in the new example but quoted only the rule for map omissions. That span could not support the two bounds.

### Separate manual coverage

For each flagged treatment we commissioned **two new writers**, one per condition, with the original prompts and isolated workspaces. The manual writers used the parent session's default model and effort without prior conversation. Their CLI model and read traces could not be verified. Independent CLI sessions read, graded and compared the imported work. No manual response filled a cell in the table above.

| Run | Case | Baseline / skill levels | Transfer | Preference |
| --- | --- | --- | --- | --- |
| `bound9` | `e2` tracer bound | 5 / 5 | Both pass | Tie |
| `image9b` | `e4` first repeat | 5 / 5 | Both pass | Loss |
| `image9c` | `e4` second repeat | 5 / 5 | Both pass | Loss |

All six experimental outputs were assessed, with no hard failures. Both `e4` skill readers allowed an undetected narrower fissure. The comparison judges wanted a shorter account, a single specimen stated explicitly and the resolution guarantee applied across all images. One also distinguished the observed fissure's onset from the time the first fissure opened.

## Interpretation

The revised skill can carry synthesis within a short outline and preserve a one-sided detection guarantee. The implicit outline still exceeded scope twice without observable reads. Explicit invocation is the better supported option for a tight format in this sample. Follow-up work covers [implicit selection](https://github.com/angzeli/codex-skills/issues/11) and [prose economy](https://github.com/angzeli/codex-skills/issues/12). These synthetic trials leave general effectiveness and acceptance open. No human preference or editing time was measured.

## Replay

Use the evaluation files accompanying this record with the runtime from the indicated revision. From `evals/angze-manuscript`, start with unused run names. Replaying the published tasks measures exposed cases. The study covered the affected cases, controls and fresh holdouts.

```sh
set -eu
frozen=$(python3 run.py fingerprint)
test "$frozen" = "21b34ce4fe2cc203c2de160871bb1a8bfcc023c7017662dc0ff8997f883c5f2f"
for run in final9 final9-b final9-c; do
  set -- p3 e4 x10
  if [ "$run" = final9 ]; then set -- "$@" p8 b4 x6 b2 n2 e2 e3 p9 x9 h12 h13 h14 h15; fi
  python3 run.py probe --run "$run" --live
  python3 run.py write --run "$run" --frozen "$frozen" --case "$@" --jobs 3 --live
done
for run in final9 final9-b final9-c; do
  set -- p3 e4 x10
  if [ "$run" = final9 ]; then set -- "$@" p8 b4 x6 b2 n2 e2 e3 p9 x9 h12 h13 h14 h15; fi
  python3 run.py judge --run "$run" --case "$@" --jobs 3 --live
  python3 run.py summary --run "$run" --case "$@"
done
```

Both `h14` writers and the `h15` baseline timed out at 120 seconds. The driver archived the attempts. Resume skipped the completed `h15` treatment, generated the three missing outputs serially and scored only missing packets.

```sh
python3 run.py write --run final9 --case h14 h15 --frozen "$frozen" --jobs 1 --timeout 240 --live
python3 run.py judge --run final9 --case h14 h15 --timeout 240 --jobs 2 --live
python3 run.py summary --run final9 --case p3 e4 x10 p8 b4 x6 b2 n2 e2 e3 p9 x9 h12 h13 h14 h15
```

For the earlier revisions use their own fingerprints. The `scope9` series used `p3 e4` each time and added `p8 b4 x6 e2 e3` in the first run. The `outline9` series used `p3 e4 x10` each time and added `p8 b4 x6 b2 n2 e2 e3` in the first run. Each series used suffixes `-b` and `-c` for its repetitions.

For blocked pairs, follow the [manual import instructions](../../evals/angze-manuscript/README.md) with a distinct run for each pair. The example uses `bound9`. Substitute `image9b` or `image9c` and `e4` for the repetitions. At `fe949a9` use `tracer9` for `e2` and `fissure9` for `e4`. Leave the original flagged runs intact.

```sh
run=bound9
id=e2
python3 run.py prepare --run "$run" --case "$id" --frozen "$frozen"
# Supply each independent reply and its conditions in the corresponding manual.json.
python3 run.py import --run "$run" --case "$id" --frozen "$frozen"
python3 run.py judge --run "$run" --case "$id" --live
python3 run.py summary --run "$run" --case "$id"
```
