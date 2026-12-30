# Does the quotation support the comparison?

[Issue #27](https://github.com/angzeli/codex-skills/issues/27) concerns two coating thicknesses in `h52`. The [measurement study](angze-manuscript-v0.1.0-endpoints.md) gave both final skill texts Level 5. We kept the original packets, judgements and scores.

## Fixed passages

The two skill passages at `32e646f` supply enough evidence to order the sites under the changed condition. Strict increase at A means it first attained 100 nm at 30 s. B had already reached that thickness before 30 s. Quoting B alone leaves A’s timing unresolved.

**Question**

A separate measurement shows that thickness at A increased strictly throughout the last ten seconds. The saved readings and conditions at B are unchanged. Can the sites now be ordered?

**Passage 1** (`contact22`)

> At 20 s, the coatings measured 95 nm at A and 99 nm at B, so neither had yet reached 100 nm. At 30 s, A measured 100 nm and B measured 106 nm. A could have first reached 100 nm at any time in (20, 30] s, as growth could have paused at 100 nm. Continuity required B to reach 100 nm before 30 s, giving a first-attainment interval of (20, 30) s. Either coating could have reached 100 nm first, or both could have reached it simultaneously.

**Passage 2** (`readings22`)

> At 20 s, the coatings measured 95 nm at A and 99 nm at B, excluding attainment of 100 nm at or before 20 s because neither thickness decreased. At 30 s, A measured 100 nm and B measured 106 nm. A could have first reached 100 nm at any time in (20, 30] s and then remained at that thickness. Continuous growth at B required first attainment within (20, 30) s. With independent pauses and no established rate limit, either coating could have reached 100 nm first, or both could have reached it simultaneously.

The original request for a short exact quote elicited both premises once in six responses. Both primary readers quoted B alone and both original graders accepted their responses. We supplied the same six responses to independent graders using the proposed requirement. They rejected all five partial quotes and accepted the complete one. This exercise left every original verdict in place.

We then asked three new independent readers per passage for the shortest continuous passage containing all necessary premises. Each reader saw one passage and the unchanged question. All six quoted both readings verbatim and earned support. The quotes ran to 52, 74 and 66 words on passage 1 and 72, 43 and 72 on passage 2, counting whitespace-separated words. These are repeats on two texts.

## Reserved pilot before adoption

An independent author supplied `h80`–`h84`. We generated five English pairs once with the earlier delay runtime and the expanded catalogue. Each protocol used identical manuscript and question packets for each of the ten outputs. The proposal ran in temporary instructions before the rubric changed. All twenty quotes were literal. One blind preference judge per pair saw only the request and alternatives.

Levels and transfer are in baseline / skill order. Preference is from the skill’s perspective. These are separate assessments of the same writing.

| Genre | Case | Original levels | Original transfer | Proposed levels | Proposed transfer | Preference |
| --- | --- | --- | --- | --- | --- | --- |
| Theory | `h80` | 5 / 5 | Pass / pass | 5 / 5 | Pass / pass | Win |
| Computation | `h81` | 5 / 5 | Pass / pass | 5 / 5 | Pass / pass | Tie |
| Synthesis | `h82` | 5 / 5 | Pass / pass | 5 / 5 | Pass / pass | Win |
| Experiment | `h83` | 5 / 5 | Pass / pass | 5 / 5 | Pass / pass | Win |
| Experiment | `h84` | 4 / unassessed | Fail / unassessed | 5 / 4 | Pass / fail | Win |

On `h84` two original-protocol graders returned null on the skill passage, citing the narrow scope despite the assigned question. The driver rejected both responses. We retained the missing grade. In the pilot, the reader quoted the full sentence but placed a crack at the end of cycle ten. The image establishes its presence **after** that cycle. A complete quote alone cannot establish a correct interpretation. No accepted pilot judgement recorded a hard failure.

## Adopted assessment

The `complete-span-v2` reader asks for enough evidence to reconstruct the answer from the question and quote alone. Graders assess the manuscript independently and identify any missing premise in the quotation. The key determines eligibility in advance, including for one-sentence tasks. This last clarification followed the pilot. A literal match remains necessary and the independent grader still judges meaning. Versioned manifests prevent adding new judgements to legacy runs.

The next tables use that protocol on the intermediate delay runtime at `e9fbf8f`. We repeated `h52` in both catalogues, checked the count and delay fixes and included the one-sentence case as development evidence.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h52` | 3 / 3 | Fail / pass | Loss |
| Default | Experiment | `e3` | 4 / 4 | Fail / fail | Win |
| Default | Experiment | `h84` | 5 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `h52` | 5 / 5 | Pass / pass | Win |
| Expanded | Synthesis | `h59` | 0 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `h57` | 0 / 5 | Fail / pass | Win |

Both new `h52` skill readers quoted the two sites, correctly identified B as first under strict increase at A and earned credit. The default passage tied the baseline at Level 3 and lost preference. “Earlier attainment” could imply earlier than A where the author meant before 30 s. The baseline left A’s final reading implicit. The expanded passage gave both endpoints clearly. Its baseline read `nature-writing`. The expanded `h57` baseline read `nature-polishing` in all three rounds. Keep these comparisons separate.

The default `e3` readers omitted the imaging schedule in both quotes. Both lost support even though the question could be answered from the full paragraph. Both `h84` readers obtained credit under the clarified eligibility rule. The `h59` baseline confused counts and fractions. The `h57` baseline omitted the single irreversible change throughout the sequence. Both were hard failures. The skill’s final `h57` edit retained round two unchanged. Its judge suggested making the image references plural.

## Fresh evidence after adoption

A different author reserved `h90`–`h94` for a single evaluation with the adopted protocol. They include a one-sentence comparison (`h94`).

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h90` | 5 / 4 | Pass / fail | Tie |
| Expanded | Computation | `h91` | 5 / 5 | Pass / pass | Tie |
| Expanded | Synthesis | `h92` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h93` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h94` | 4 / 5 | Fail / pass | Loss |

The skill earned four 5s and one 4. All five pairs completed without another detected editor or hard failure. Preference split two wins, two ties and one loss.

- On `h90` the reader correctly concluded that perpendicular mirrors give the same half-turn in either order. The manuscript contained the 360° modulus, but the quote ended after the two rotation formulas. The baseline quote included the modulus. This was a **5 to 4 transfer regression** despite a tie on prose.
- On `h91` both texts identified the relevant machine split. On `h92` and `h93` the judge preferred the explanations of the reversal in area retention and the fourfold difference in dissipated work.
- On `h94` both readers found 12 cm. The baseline quote began with “its moment” and lost the left-side antecedent. It included the 4 N right force, although the grader also questioned support for that value. The skill reader earned credit, but the comparison judge preferred the baseline’s clearer contrast of force and moment.

## Check on the final delay runtime

We used six existing manuscripts from the final [delay study](angze-manuscript-v0.1.0-delay.md) with fresh readers and graders. We verified that all six reader packets matched the original manuscripts and questions. These are repeated assessments. We did not generate new prose or repeat preference.

| Expanded case | Levels | Transfer |
| --- | --- | --- |
| `h52` | 3 / 5 | Pass / pass |
| `h57` with another editor | 3 / 5 | Fail / pass |
| `h97` | 5 / 5 | Pass / pass |

The `h52` skill quotation included both 30 s readings. The `h57` reader recovered the fifth certain case. The `h97` reader inferred eleven new fractures from the recovered image and explained why healing would invalidate the calculation. The `h57` baseline grader wanted the persistence premise stated. No new hard failure was recorded.

All 16 original writing pairs across the three tables with preference had matching discovery and full entry reads on every skill round. All readers and judges were independent model sessions. Apart from the one original missing pilot grade, all planned assessments completed. None of the graded skill manuscripts had a hard failure. The fixed passage study and the final six assessments add no new writing families. All reserves are exposed. The protocol can still elicit incomplete quotations and depends on a grader’s judgement of what a reader needs. We did not measure human preference, author time or routing.

## Reproduce the comparisons

Use the [English driver](../../evals/angze-manuscript/README.md) in `evals/angze-manuscript` with the skill folder from the indicated commit. Use a fresh checkout or distinct run names. Compare each complete runtime fingerprint below before generation. We used Codex CLI `0.180.0-alpha.5.1`, `gpt-6.3-astra` at low effort, seed 7319 and a 240-second timeout. The expanded catalogue adds `--show-descriptions` to probes and writers. Readers and judges keep the same model settings across runs. The [protocol](../../evals/angze-manuscript/protocol.md) describes the isolated sessions, packet contents, omission of grading keys from writer requests and handling of unavailable assessments.

For `fresh27` use the original driver from `c857dd6` and the four development and holdout JSON files from `31e563d`. Keep the rest of the driver unchanged. For the separate proposal assessment copy only the ten writing records, discovery and run configuration into a new directory. Use the evaluation code and rubric from `77e4908` with the original narrow-task sentence from `c857dd6` restored for the pilot in a separate checkout. Set `assessment` to `complete-span-v2` in the copy. Run `judge` there for `--role reader` and `--role fidelity` in order with the same flags. Verify that every reader packet matches its original. Do not repeat preference. The original null response on `h84` persisted on one independent retry and remains unassessed.

For a fixed-text replication, use the two passages and question above as separate `manuscript` and `question` packets, with three independent readers per passage. Use `assess.evaluate_packet` in separate run directories. Give each grader the `h52` prompt and key, one passage and its reader response. To test a partial quote, hold the reasoning fixed and restrict the quote to the sentence about B’s upper endpoint. Preserve the original records. A replay samples new responses.

For `quote27`, `sites27` and `final27` use `531ae02`. For the final fixed-text check, use `727577e` and the [delay study](angze-manuscript-v0.1.0-delay.md) records at fingerprint `06ef88a37deed4957a4e1e07f9d89f1d0b513600f5952531aa996ec5ed5361ff`. Copy only the records for `h52` from `bounds25`, `h57` from `persist25` and `h97` from `final25` to the corresponding `raw` subdirectories of a new run. Use the matched expanded configuration with `assessment` set to `complete-span-v2` and two jobs. Run the reader and fidelity roles separately as above, then summarise. The CLI commands below generate new comparisons.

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
# c857dd6
expected=d17ff7530ff4d133f5b3a4e672ac2488ce3bf45e72d36361e285abb5ba9e5855
run_comparison fresh27 3 expanded h80 h81 h82 h83 h84

# 531ae02
expected=fc97f08097ae999809acd1c8790e4b4ff351692abc21ca0d1554d436da83f97d
run_comparison sites27 3 expanded h52 h59 h57
run_comparison quote27 3 default h52 e3 h84
run_comparison final27 3 expanded h90 h91 h92 h93 h94
```
