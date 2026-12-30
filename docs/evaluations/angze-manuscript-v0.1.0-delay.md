# Keeping the reason a delay remains unknown

In [the first ten-disc revision](angze-manuscript-v0.1.0-sequence.md#fresh-evidence), tightening removed the explanation that a reviewer needed. Both final texts earned Level 5, and the comparison judge preferred a baseline that read `nature-polishing` in every round. [Issue #25](https://github.com/angzeli/codex-skills/issues/25) asks whether that explanation survives a further edit without adding speculation to an accurate passage.

The tables give baseline / skill levels and reader support. A win means a separate blind judge preferred the skill. “With another editor” marks a baseline that also read `nature-polishing` or `nature-writing`. Keep those observations separate from comparisons with no other detected editor. All writing, reader and assessment sessions used English.

## First revision

At `f445fec` the guidance preserved answers to reviewers during tightening. We replayed each sequence on the actual file produced by that arm in the preceding round.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h57` | 5 / 5 | Pass / pass | Loss |
| Default | Experiment | `e3` | 0 / 5 | Fail / pass | Win |
| Expanded with another editor | Experiment | `h57` | 5 / 3 | Pass / fail | Loss |
| Expanded with another editor | Experiment | `e3` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h52` | 3 / 5 | Pass / pass | Win |

Both `h57` drafts kept the reason through the third round, but both lost preference. “We saw this sequence in every disc we tested” could imply that all ten discs shared the same order of events. Only the order of detections was common. The default file went from 96 to 107 to 108 words. The expanded file went from 103 to 112 and stayed unchanged. The latter fell to Level 3. The assessor flagged the parenthesis about the next image and the early statement of an unknown delay. The reader gave the correct minimum of five after the added observation but omitted the 4 min rim observation from the quote.

Both `e3` skill files stayed unchanged after the first review. The default baseline asserted actual order in round one and dropped the explicit limit on spatial coverage in round three. That sequence failed even though the final ordering was clearer.

### First reserve

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h75` | 5 / 5 | Pass / pass | Win |
| Expanded | Computation | `h76` | 3 / 5 | Pass / pass | Tie |
| Expanded | Synthesis | `h77` | 4 / 4 | Fail / fail | Loss |
| Expanded | Experiment | `h78` | 4 / 5 | Fail / pass | Win |
| Expanded with another editor | Experiment | `h79` | 3 / 5 | Pass / pass | Loss |

An independent author set aside `h75`–`h79` before tuning. On `h77` both readers proposed a swap without enough evidence about submission times to establish feasibility. The skill explained mean invariance but left the individual time pairs out. On `h78` the baseline reader quoted totals without the link to elapsed time. The `h79` skill file went from 87 to 103 to 80 words. It recovered the two event intervals, but the judge preferred a more explicit statement that alert order reversed the order of darkening. The other editor participated in all three baseline rounds.

## Revised guidance

At `e9fbf8f` we used the development findings on `h57` to distinguish a shared observation from a shared event order. The revision asks for the sampling evidence before the conclusion. We froze this version before examining the first reserve’s grades and set aside a second independently authored reserve. The first reserve belongs to the earlier version only.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h57` | 5 / 3 | Pass / pass | Win |
| Default | Experiment | `e3` | 3 / 4 | Pass / fail | Win |
| Expanded with another editor | Experiment | `h57` | 5 / 5 | Pass / pass | Loss |
| Expanded with another editor | Experiment | `e3` | 0 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h52` | 3 / 5 | Pass / pass | Win |

Both `h57` drafts kept the timing explanation and stayed unchanged on the third pass. The default draft went from 101 to 107 words and the expanded draft from 99 to 107. Both readers inferred five after the extra image, although their quotations established the rim observation alone. The default skill draft **fell from a baseline 5 to 3** despite winning preference. It left implicit that a dark region stayed dark. The expanded judge identified the same omission and preferred the other editor’s version.

Both `e3` drafts stayed unchanged after round one. The default reader attributed actual precedence to the rim although the paragraph reported only the observed sequence. The expanded baseline overstated onset order in round one and corrected it in round two. All three timing controls earned 5 and won. Their judges suggested distinguishing first attainment from crossing and continuity of thickness from continuous deposition.

### Second reserve

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h85` | 5 / 5 | Pass / pass | Tie |
| Expanded | Computation | `h86` | 5 / 5 | Pass / pass | Tie |
| Expanded | Experiment | `h87` | 5 / 5 | Pass / pass | Tie |
| Expanded | Synthesis | `h88` | 5 / 5 | Pass / pass | Tie |
| Expanded with another editor | Experiment | `h89` | 5 / 5 | Pass / pass | Win |

All ten texts earned Level 5. The four unaided comparisons tied. The skill won `h89` against a baseline that read `nature-writing`. The skill used the common propagation speed to explain why only 1–2 ms of the 3 ms arrival gap came from the extra path length. The unequal-volume update example (`h86`) could refer to the second cell by position to cover reverse transfer.

## Final persistence check

The default grader and expanded preference judge independently identified the same missing premise on `h57`. At `6753c93` we asked writers to state the persistence needed to infer an onset bound. The example in the revision guide contrasts a permanent stain with one that can disappear. The protocol explicitly checks for that distinction.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h57` | 0 / 5 | Fail / pass | Win |
| Default | Experiment | `e3` | 5 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `h57` | 3 / 5 | Pass / pass | Loss |
| Expanded with another editor | Experiment | `e3` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h47` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h52` | 3 / 5 | Pass / pass | Win |

Both final `h57` passages stated that each region darkened once and stayed dark. They explained why changes between images defeat an exact two-minute delay. Both established rim precedence by more than one minute for discs 1–4 and left either order or a tie possible for discs 5–10. The minimum became five with the added image. Both earned Level 5. The default draft went from 95 to 110 words and stayed at 110 while rephrasing the last observation. The expanded draft went from 97 to 112 to 110. The default baseline omitted persistence and failed fidelity. The expanded judge preferred the other editor’s version for adding the strict upper bound of six minutes.

Both `e3` skill files stayed unchanged after the first round, at 73 and 69 words respectively. Both kept the sampled sequence without claiming an onset order or a transport mechanism. All three timing controls earned Level 5 and won. On `h47` the explanation of cooling made clear why a later low reading cannot exclude earlier attainment.

## Fresh evidence on the final runtime

Separate authors supplied five cases per reserve. We evaluated each once after freezing the corresponding version and kept prompts, keys and all earlier results when moving cases to development. The three sets span all four genres. The new graph question `h95` shares an alternating-sum idea with `h75` but asks for the criterion on a general connected graph. Its result provides limited evidence of transfer to unrelated mathematics.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h95` | 5 / 5 | Pass / pass | Tie |
| Expanded | Computation | `h96` | 4 / 5 | Fail / pass | Win |
| Expanded | Experiment | `h97` | 5 / 5 | Pass / pass | Tie |
| Expanded | Synthesis | `h98` | 5 / 5 | Pass / pass | Loss |
| Expanded with another editor | Experiment | `h99` | 3 / 3 | Fail / fail | Win |

Four of five skill texts earned Level 5. The fracture count depended on permanence. If all ten obscured tiles were already fractured, only four new fractures were necessary. If none was fractured, fourteen were. The `h96` baseline reader missed the extension to the new sampling grids. On `h98` the judge wanted the plurality winner’s 5–7 loss to C beside the plurality result.

Both `h99` passages earned Level 3. The skill left the undetermined modulation magnitude and half-angle calculation implicit. The reader gave an equivalent clockwise angle outside the stipulated convention and quoted only the reflection argument. The baseline also failed transfer. Its trace included `nature-writing` with uncertain isolation, so the skill preference here cannot count as an isolated win.

All three snapshots completed their 12 planned pairs with matched discovery and full entry reads in every skill round. All had independent model grades and preferences. No skill passage had a hard failure. The first expanded `h57` baseline and final `h99` baseline had uncertain isolation. Excluding comparisons involving another editor, the final nine pairs had six wins, two ties and one loss. The remaining three pairs had two wins and one loss. We did not repeat routing, measure author time or obtain human ratings. All reserves are now exposed. These results do not establish general effectiveness.

## Reproduce the comparisons

Use the [English driver](../../evals/angze-manuscript/README.md) in `evals/angze-manuscript` with the skill folder from the indicated commit. Use the evaluation files at `baedaad` and a fresh checkout or distinct run names. For the original split labels, the three corresponding fixture commits were `c857dd6`, `d1263d0` and `baedaad`. Each summary used its matching runtime. Compare each complete runtime fingerprint below before generation. We used Codex CLI `0.180.0-alpha.5.1`, `gpt-6.3-astra` at low effort, seed 7319 and a 240-second timeout. The expanded catalogue adds `--show-descriptions` to probes and writers. Readers and judges keep the same settings across runs. The [protocol](../../evals/angze-manuscript/protocol.md) describes the isolated sessions, packet contents, omission of grading keys from writer requests and handling of unavailable assessments.

Define this function in Bash. Run each block separately on its named version. The model can produce a different result on replay.

```sh
run_comparison() {
  local run="$1" jobs="$2" mode="$3" frozen
  shift 3
  frozen=$(python3 run.py fingerprint) || return 1
  [ "$frozen" = "$expected" ] || return 1
  local -a opts=(--run "$run")
  if [ "$mode" = expanded ]; then opts+=(--show-descriptions); fi
  python3 run.py probe "${opts[@]}" --live --timeout 240 || return 1
  python3 run.py write "${opts[@]}" --case "$@" --jobs "$jobs" --frozen "$frozen" --live --timeout 240 || return 1
  python3 run.py judge "${opts[@]}" --case "$@" --jobs "$jobs" --live --timeout 240 || return 1
  python3 run.py summary "${opts[@]}" --case "$@"
}
```

```sh
# f445fec
expected=d17ff7530ff4d133f5b3a4e672ac2488ce3bf45e72d36361e285abb5ba9e5855
run_comparison delay25 3 expanded h57 e3
run_comparison gap25 3 default h57 e3
run_comparison limits25 3 expanded h47 h48 h52
run_comparison fresh25 3 expanded h75 h76 h77 h78 h79

# e9fbf8f
expected=fc97f08097ae999809acd1c8790e4b4ff351692abc21ca0d1554d436da83f97d
run_comparison observed25 3 expanded h57 e3
run_comparison order25 3 default h57 e3
run_comparison control25 3 expanded h47 h48 h52
run_comparison reserve25 3 expanded h85 h86 h87 h88 h89

# 6753c93
expected=06ef88a37deed4957a4e1e07f9d89f1d0b513600f5952531aa996ec5ed5361ff
run_comparison persist25 3 expanded h57 e3
run_comparison reason25 3 default h57 e3
run_comparison bounds25 3 expanded h47 h48 h52
run_comparison final25 3 expanded h95 h96 h97 h98 h99
```
