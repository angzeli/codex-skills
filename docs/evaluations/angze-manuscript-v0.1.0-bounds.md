# When did each signal first reach the threshold?

[Issue #19](https://github.com/angzeli/codex-skills/issues/19) arose from two [English experiments](angze-manuscript-v0.1.0-onset.md#fresh-english-evidence) at `e9ee36a`. Both skill paragraphs earned Level 5 and both readers supported their answers. Both comparison judges preferred the baseline. The heating paragraph left the two upper bounds implicit. In the shaft test the reader had to combine two intervals to find the earliest possible return crossing.

## What the records support

- **Winding temperature (`h47`).** At power-on both sections were below 70 °C. The inner section first reached 70 °C after power-on and before minute four. The outer section did so after power-on and before minute nine. Its reading of 62 °C at minute four excludes that instant. It could have heated and cooled before then. Either section could have reached 70 °C first, or they could have reached it together.
- **Shaft torque (`h48`).** The return torque first reached 18 N·m strictly between 0 and 12 s. It was below the threshold at 6 s, so the first crossing could fall on either side of that reading. The drive maximum was still below threshold at 12 s and above it at 16 s. The return shaft therefore crossed first.

Continuity makes each upper bound strict because the later reading is strictly above threshold. A low running maximum rules out a crossing throughout its record. A low snapshot rules out only its own instant.

## How to read the results

Each row gives the baseline and skill levels, then the two reader outcomes and the anonymous preference for the skill. A reader saw the final passage and one new question. A separate judge checked support against the hidden key. A third comparison used the request and anonymous drafts without the key, reader answers or levels. These are independent model sessions on synthetic evidence. They do not estimate human preference. Counts refer to pairs within each condition. Repeated prompts, rounds and comparisons of saved drafts add no new families.

## Final comparisons at `2c8db6f`

Both timing paragraphs won against fresh baselines in both settings. All four skill readers passed and all four paragraphs earned Level 5. The two expanded readers recovered the different effects of the changed conditions. If the outer section never cooled through minute four, the inner section reached the threshold first. If the drive reading was instantaneous, the shaft order could no longer be inferred.

| Catalogue | Experiment | Levels | Readers | Preference |
| --- | --- | --- | --- | --- |
| Default | `h47` temperature | 5 / 5 | Pass / pass | Win |
| Default | `h48` torque | 5 / 5 | Pass / pass | Win |
| Expanded | `h47` temperature | 5 / 5 | Pass / pass | Win |
| Expanded | `h48` torque | 3 / 5 | Pass / pass | Win |

Against the [saved skill paragraphs](#fixed-texts-for-the-extra-comparisons), the expanded temperature revision won and the torque revision tied. The temperature judge wanted simultaneous attainment stated explicitly. The torque judge found the interval easier to locate in the revision and the original slightly shorter. Neither torque draft needed repair. The matched judges suggested “first attainment” for a possible touch without passage, temperatures instead of sections as the recorded quantities, and an explicit start time for the drive maximum.

### Related experiments

| Catalogue | Experiment | Levels | Readers | Preference |
| --- | --- | --- | --- | --- |
| Default | `e3` discs | 0 / 3 | Pass / fail | Loss |
| Expanded | `e4` detection | 5 / 5 | Pass / pass | Win |
| Expanded | `h7` crystal paper | 0 / 5 | Pass / pass | Win |
| Expanded | `h42` tracer | 5 / 5 | Pass / pass | Tie |
| Expanded | `h43` release | 5 / 5 | Pass / pass | Win |
| Expanded with another editor in baseline | `e3` discs | 5 / 5 | Pass / pass | Loss |

The default `e3` skill fell from Level 5 in the [previous study](angze-manuscript-v0.1.0-onset.md#final-test-of-the-original-case) to Level 3. Round two added “though either region could have crossed first” between observations. Round three left it unchanged. The reader correctly allowed a centre crossing at minute three and quoted the two relevant images. The grader marked transfer false and criticised the interruption without identifying a missing part of the reader’s answer. We retained that decision. The preferred baseline asserted actual onset order in round one, a hard error even though round two corrected it.

The expanded `e3` baseline read `nature-polishing` in all three rounds. The 71-word skill draft remained unchanged, earned 5 and passed transfer. The judge wanted clearer wording that all twelve discs followed the entire sequence. Both preference losses and the disputed support judgement are tracked in [#21](https://github.com/angzeli/codex-skills/issues/21).

The crystal paper used 177 words including headings and caption. The baseline used 205, the second baseline hard error. The skill could also mention same-crystal tracking in the Results. In `h42` both texts gave all three possible orders. In `h43` the skill explained why release order reversed the pulse order and recovered a 1–3 ms separation.

All ten development pairs completed. Nine had matched discovery and no other observed skill reads. The expanded `e3` comparison above is the exception. Isolation of its baseline was uncertain in round one. All treatment rounds showed a complete entry read. No skill output had a hard error.

## Fresh English evidence

A separate author reserved five new families before the first edit. The runtime editor opened them after the second freeze. We moved `h45`–`h49` to development, verified all 109 existing prompts and keys unchanged, then tested `h50`–`h54` once with descriptions shown. All five pairs completed with matched catalogues and complete skill entry reads. Both arms passed every hard check. Each arm passed four of five transfer checks, on different cases. The four pairs with no other detected skill read all favoured the skill. The computation baseline also read `nature-writing` and tied. We keep that pair separate despite the driver reporting supported isolation.

| Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- |
| Theory | `h50` walk maximum | 5 / 5 | Pass / pass | Win |
| Computation with another editor in baseline | `h51` iteration cap | 4 / 5 | Fail / pass | Tie |
| Experiment | `h52` coating thickness | 3 / 3 | Pass / fail | Win |
| Experiment | `h53` carriage positions | 3 / 5 | Pass / pass | Win |
| Synthesis | `h54` partial inspection audit | 5 / 5 | Pass / pass | Win |

The walk proof constructed every admissible maximum. Both computation drafts gave 7–23 solves at the cap. The baseline reader quoted only evidence for the lower bound. The inspection synthesis gave two arrangements attaining 60 and 76 joint passes.

The coating paragraph correctly distinguished (20, 30] s at A from (20, 30) s at B. It left A’s final measurement implicit. The reader inferred the new order correctly but cited only B. The judge preferred the skill’s explanation of the plateau and suggested “continuity of thickness” to avoid implying uninterrupted deposition. [Issue #22](https://github.com/angzeli/codex-skills/issues/22) records this transfer loss.

The carriage paragraph showed that the first visits were in [6, 7] s and [9, 10] s, giving a minimum separation of 2 s. The proposed one-second stops to attain the endpoints could specify the observation spans for P and Q.

All five cases are now exposed. Reserve new families before another fresh evaluation. This targeted study did not rerun the routing matrix, estimate editing time or test general effectiveness.

## First revision at `77a4fe8`

This version asked for the tightest lower and upper bounds. All nine experimental pairs completed. The only other observed skill read was `nature-polishing` in all three rounds of the expanded `e3` baseline. Its isolation was uncertain in rounds one and three. It is listed separately below. Every skill writer read the complete entry.

| Catalogue | Experiment | Levels | Readers | Preference |
| --- | --- | --- | --- | --- |
| Default | `h47` | 5 / 5 | Pass / pass | Win |
| Default | `h48` | 5 / 5 | Pass / pass | Win |
| Expanded | `h47` | 5 / 5 | Pass / pass | Tie |
| Expanded | `h48` | 5 / 5 | Pass / pass | Loss |
| Expanded | `e4` | 5 / 5 | Pass / pass | Tie |
| Expanded | `h7` | 0 / 0 | Pass / pass | Win |
| Expanded | `h42` | 5 / 5 | Pass / pass | Win |
| Expanded | `h43` | 4 / 5 | Fail / pass | Loss |
| Expanded with another editor in baseline | `e3` | 5 / 5 | Pass / pass | Win |

The direct comparison with the original skill text favoured the new paragraph in both cases. The `h47` judge still wanted an explicit mention of simultaneous crossings and smoother phrasing of the later readings. The `h48` judge needed no repair. Against a fresh baseline, the `h48` judge preferred the draft that explicitly split the possible interval around the low reading at six seconds. The next revision asks whether first attainment could fall on either side of an excluded instant.

The only hard failures were both crystal papers (`h7`). The baseline used 201 words and the skill 189 against 185 allowed, a drop from Level 5 for the previous skill. The revision extends the existing space allowance to complete papers and retains the instruction to preserve required values first. In `h43` the comparison judge preferred opening with the reconstructed order of release. The baseline reader missed the transfer question. In `e3` the 68-word skill draft survived the final review unchanged.

## Reproduce the comparisons

Use the [English driver](../../evals/angze-manuscript/README.md) in `evals/angze-manuscript` with the skill folder from the indicated commit. Use a fresh checkout or distinct run names. Compare each complete runtime fingerprint below before generation. We used Codex CLI `0.180.0-alpha.5.1`, `gpt-6.3-astra` at low effort, seed 7319 and a 240-second timeout. The expanded catalogue adds `--show-descriptions` to probes and writers. Readers and judges keep the same settings across runs. The [protocol](../../evals/angze-manuscript/protocol.md) describes the isolated sessions, packet contents, omission of grading keys from writer requests and handling of unavailable assessments.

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
# 77a4fe8
expected=668075770fe4a6bbae583650cbd33bc68b394d7d5a43f66325db0431b2c6657f
run_comparison bounds19 2 expanded h47 h48
run_comparison plain19 2 default h47 h48
run_comparison control19 3 expanded e3 e4 h7 h42 h43

# 2c8db6f
expected=5aff8065dcc703b09fc62ffc35cddeeff6fa2c873a454d9b87d6459f86f01e80
run_comparison interval19 2 expanded h47 h48
run_comparison short19 3 default h47 h48 e3
run_comparison checks19 3 expanded e3 e4 h7 h42 h43
run_comparison fresh19 3 expanded h50 h51 h52 h53 h54
```

## Fixed texts for the extra comparisons

For each case below compare the original with one revision at a time. Use `assess.context` on the development case for `request`. Assign the original to the baseline label and the revision to the treatment label from `labels_for(7319, id)`. Give `evaluate_packet` only the request and the two one-element lists of paragraphs under A and B with the `comparison` role. Use a different output directory per revision. Keep the version names and results out of the packet.

### h47

Original (`e9ee36a`)

> At power-on, both sections were at 25 °C. At 4 min, the inner section was at 74 °C and the outer section at 62 °C. At 9 min, their temperatures were 76 °C and 73 °C, respectively. Although the inner section was the first recorded above 70 °C, either section could have reached 70 °C first, or both could have reached it simultaneously. The outer section could have reached 70 °C and cooled to 62 °C before the 4 min reading.

First revision (`77a4fe8`)

> Both sections were at 25 °C at power-on. At 4 min, the inner and outer sections were at 74 °C and 62 °C, respectively, and at 9 min, at 76 °C and 73 °C. Although the inner section was first observed above 70 °C, either section could have reached it first. Both first reached 70 °C after power-on, the inner section before 4 min and the outer section before 9 min. The outer section could have cooled to 62 °C after an earlier crossing.

Second revision (`2c8db6f`)

> Both sections were at 25 °C at power-on. The inner and outer sections recorded 74 °C and 62 °C, respectively, at 4 min and 76 °C and 73 °C at 9 min. Although the inner section was first observed above 70 °C, either section could have reached 70 °C first. The inner section first reached 70 °C after power-on but before 4 min, and the outer section after power-on but before 9 min, possibly before 4 min if it subsequently cooled.

### h48

Original (`e9ee36a`)

> The return shaft reached 18 N·m first. Its instantaneous torque rose from 11 N·m at 6 s to 21 N·m at 12 s, establishing a crossing between these readings without excluding an earlier crossing between 0 and 6 s. The drive shaft’s continuously recorded maximum torque since the start of the test was 17 N·m at 12 s and 20 N·m at 16 s, placing its first crossing strictly between 12 and 16 s.

First revision (`77a4fe8`)

> The return shaft reached 18 N·m first, after 0 s and before 12 s. Its instantaneous torque was 21 N·m at 12 s, and the reading of 11 N·m at 6 s did not exclude an earlier crossing. The drive shaft’s running maximum rose from 17 N·m at 12 s to 20 N·m at 16 s, placing its first crossing strictly after 12 s and before 16 s.

Second revision (`2c8db6f`)

> The return shaft reached 18 N·m before the drive shaft. Its instantaneous torque rose from zero at 0 s to 21 N·m at 12 s, placing its first crossing strictly between 0 and 12 s. The instantaneous reading of 11 N·m at 6 s allows a first crossing either before or after 6 s. The drive shaft’s running maximum increased from 17 N·m at 12 s to 20 N·m at 16 s, placing its first crossing strictly between 12 and 16 s.
