# Which measurements establish a time bound?

In the [original coating comparison](angze-manuscript-v0.1.0-bounds.md#fresh-english-evidence), both paragraphs earned Level 3. The skill won preference and gave both correct intervals, yet its reader quoted support for B alone. The grader withheld credit. [Issue #22](https://github.com/angzeli/codex-skills/issues/22) asks whether stating both final measurements makes the change in order easier to justify.

## The distinction to preserve

At 20 s both coatings were below 100 nm. Neither could decrease. At 30 s A measured exactly 100 nm and B measured 106 nm. A could first have reached the target at 30 s or earlier and then paused. B had already reached the target by continuity. Thus A’s interval is (20, 30] s and B’s is (20, 30) s. Either order or a tie fits. If A grew strictly throughout those ten seconds, it first reached 100 nm at 30 s and B was first.

We kept the 105-word request and hidden question unchanged. An independent reader saw only the final passage and question. A separate grader checked the answer and its verbatim support. An anonymous comparison judge saw the request and drafts. Each row reports baseline / skill levels and reader support, then preference for the skill. These are model judgements on synthetic cases. They do not measure human preference or editing time.

## Final comparisons at `32e646f`

All seven English development pairs completed. Every skill draft earned Level 5 and passed transfer. Neither arm had a hard failure. Both coating comparisons tied. Both three-round disc revisions preserved the [sequence repair](angze-manuscript-v0.1.0-sequence.md) and won preference. The expanded disc baseline read `nature-polishing` throughout and its isolation was uncertain. The other six pairs had no other observed editor and yielded four wins and two ties.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h52` | 3 / 5 | Fail / pass | Tie |
| Default | Experiment | `e3` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h52` | 5 / 5 | Pass / pass | Tie |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 5 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `e3` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h53` | 3 / 5 | Fail / pass | Win |

### What the readers cited

The default skill passage used 89 words. Its available evidence included this span.

> At 30 s, A measured 100 nm and B measured 106 nm. A could have first reached 100 nm at any time in (20, 30] s, as growth could have paused at 100 nm. Continuity required B to reach 100 nm before 30 s, giving a first-attainment interval of (20, 30) s.

The expanded passage used 95 words. One additional reader quoted this whole span.

> At 30 s, A measured 100 nm and B measured 106 nm. A could have first reached 100 nm at any time in (20, 30] s and then remained at that thickness. Continuous growth at B required first attainment within (20, 30) s.

Both primary readers reasoned that strict increase at A prevents an earlier plateau. They correctly put A at 30 s and B earlier. Both quoted only the last sentence of their respective spans. The graders accepted the answers. We gave each unchanged packet to two additional readers in separate sessions. All four also chose B. In all, one of six quotations contained both sites. These extra readings have no separate grades. The paired evidence is available, but selection of a complete quotation remains inconsistent. [Issue #27](https://github.com/angzeli/codex-skills/issues/27) tracks the discrepancy with the earlier grader. The expanded judge suggested “continuity of thickness” to avoid implying that deposition could never pause.

Both disc drafts stayed unchanged after the first revision, at 69 and 72 words respectively. In `h48` the writer reported that the maximum reached 20 N·m **by** 16 s. The exact time of the peak remained open. In `h53` the writer excluded a visit by the second carriage before its intermediate observation despite the possibility of reversals.

The driver confirmed matched discovery and a full entry read in every skill round. The final probes showed `angze-code-style` in both catalogues in addition to the four neighbours observed earlier. Conditions matched within pairs. Differences between versions cannot be attributed solely to the edits.

## Fresh evidence on the final version

A new author reserved five independent families before the maximum correction. We opened them after freezing `32e646f` and verified all 124 existing prompts and keys unchanged. All five pairs completed with full entry reads and no other editor detected. Neither arm had a hard error. All five skill passages earned Level 5. The five pairs yielded four preference wins and a tie.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h65` | 4 / 5 | Fail / pass | Tie |
| Expanded | Computation | `h66` | 5 / 5 | Pass / pass | Win |
| Expanded | Synthesis | `h67` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h68` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h69` | 2 / 5 | Fail / pass | Win |

The two ordered-fit proofs tied. The baseline grader accepted the reasoning but the quoted text did not appear verbatim. The vector example separated full-occupancy cost from total call time. The atlas synthesis recovered a five-point difference after reweighting. These tasks use new evidence, though grouping costs and changes of weights are familiar topics in this suite.

The vane paragraph distinguished the order of the largest recorded deflections from the unknown order of the true peaks. The pressure paragraph showed that four and six seconds were both possible above the threshold. The judge suggested “could have ranged from” to avoid implying observed variation. The baseline did not clearly state the total-duration requirement.

Both reserves are now exposed. Replace them before any new claim of unseen performance. This study did not repeat routing or estimate general effectiveness. The following sections retain earlier results separately.

## First version at `cf44329`

The first change put each reading beside the interval it bounded. The two coating paragraphs won preference. Both readers correctly chose B and both graders accepted their answers. Both quotations still supported only B. The expanded paragraph also said “continuous growth”, which can suggest uninterrupted deposition. The default version left the reason for excluding times through 20 s implicit. We retained those grades and tested a more compact comparison with a direct explanation of the lower bound.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h52` | 3 / 3 | Pass / pass | Win |
| Default | Experiment | `e3` | 0 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `h52` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 5 / 5 | Pass / pass | Tie |
| Expanded with another editor | Experiment | `e3` | 0 / 5 | Fail / pass | Loss |
| Expanded | Experiment | `h53` | 3 / 4 | Fail / fail | Win |

All seven pairs completed without skill hard failures. The expanded coating baseline read `nature-writing`. The expanded disc baseline read `nature-polishing` in all three rounds. Both disc baselines incorrectly asserted actual onset order in round one. The expanded comparison judge nevertheless preferred the baseline’s opening. Both three-round skill texts retained Level 5 and remained unchanged at the final reread.

The carriage reader gave a valid counterexample to the revised problem but cited only the common earliest arrival time. The quote did not support the other carriage’s proposed arrival. The baseline also missed transfer. Both shaft drafts allowed a crossing before the low reading and the comparison tied.

## Second version at `77ff90a`

We put the two final readings in the same sentence and explained why a lower reading excludes earlier contact for a nondecreasing quantity. All seven pairs completed without hard failures. Both coating passages and both three-round disc revisions reached Level 5.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h52` | 3 / 5 | Fail / pass | Win |
| Default | Experiment | `e3` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h52` | 3 / 5 | Pass / pass | Loss |
| Expanded | Experiment | `h47` | 5 / 3 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 3 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `e3` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h53` | 3 / 5 | Fail / pass | Win |

The default reader quoted the two intervals together. The expanded reader quoted the complete contrast between 100 nm at A and 106 nm at B. Both applied the new condition correctly. The expanded judge preferred a shorter baseline, citing repeated bounds and the difference between an unreported rate limit and an unrestricted rate. The winding paragraph won preference but fell to Level 3 because it left the observation order implicit. The next revision distinguishes the order of detection from actual crossing order in interval comparisons.

Both 69-word skill drafts for `e3` remained unchanged. The expanded disc baseline used `nature-polishing`, and its isolation was uncertain. We keep this comparison separate. In `h53` a clearer alternative to “still short of its first arrival” was “had yet to reach 12 mm.”

## Third version at `22d975b`

The third version asked the writer to distinguish detection order from first contact and to attach continuity to the measured quantity. All seven experimental pairs completed without hard errors. Every reader received credit. The expanded disc baseline used `nature-polishing`. Both disc drafts remained unchanged through the last two requests.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h52` | 5 / 3 | Pass / pass | Tie |
| Default | Experiment | `e3` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h52` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 5 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `e3` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h53` | 3 / 5 | Pass / pass | Win |

The winding paragraph recovered Level 5 by explaining a possible reversal. The shaft judge suggested using “first reached 18 N·m” for smoother prose. The expanded coating reader again quoted B alone despite giving the right answer. The default reader cited both intervals. The default paragraph fell to Level 3 because it did not explain how a pause at the target would permit earlier attainment at A. The next change explains the plateau explicitly and keeps the distinction between a continuous quantity and a process running without interruption.

## Fourth version at `87d5411`

All seven pairs completed. Both coating drafts earned Level 5 and won preference after the plateau was made explicit. The two disc drafts stayed at 74 and 65 words through all three rounds. The default disc baseline asserted an unsupported onset order in round one. The expanded disc baseline used `nature-polishing` and had uncertain isolation.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `h52` | 5 / 5 | Pass / pass | Win |
| Default | Experiment | `e3` | 0 / 5 | Fail / pass | Win |
| Expanded | Experiment | `h52` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 0 / 0 | Fail / pass | Win |
| Expanded with another editor | Experiment | `e3` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h53` | 3 / 5 | Pass / pass | Win |

### A quotation can cover just one site

We checked two more independent readers per coating passage using identical anonymous packets. All six readers, including the two primary readers, correctly identified B under strict increase at A. All three default readers quoted the two adjacent statements about A and B. All three expanded readers quoted only B. The expanded grader accepted the primary reader’s explanation of the plateau even though the quotation alone could not establish it. Additional readings have no new grades and add no writing pairs.

To repeat this diagnostic, use the `h52` treatment reader packet from `thin22` or `plateau22` for this version and `contact22` or `readings22` for the final version. Call `assess.evaluate_packet` twice with its original configuration, role `reader` and separate empty output directories. Check that each packet is identical to the original and each quoted span occurs literally in the passage. Retain the first grade regardless of later readings.

### Why this version was replaced

The skill won the torque comparison and the reader passed. But “the drive shaft’s running maximum reached 20 N·m at 16 s” assigned the peak to the time of the check. It could already have reached 20 earlier. The baseline allowed attainment at the exact instant of a below-threshold reading. Both earned 0. The preference judge missed both defects. The next revision distinguishes the recorded maximum from the time of the peak.

### First reserved set

A separate author reserved `h60`–`h64` before tuning. We opened them only after the fourth freeze. All five pairs completed with no hard failures, full entry reads and no other observed editor. All five skill readers passed. The balance baseline reader cited only the tolerance and original decision.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h60` | 5 / 5 | Pass / pass | Win |
| Expanded | Computation | `h61` | 5 / 5 | Pass / pass | Tie |
| Expanded | Experiment | `h62` | 4 / 5 | Fail / pass | Tie |
| Expanded | Experiment | `h63` | 5 / 5 | Pass / pass | Win |
| Expanded | Synthesis | `h64` | 3 / 5 | Pass / pass | Win |

The examples covered strict visibility at the edges of a slit, aliasing on a grid, truncation by a balance, temperature switching and the pooled median of binned observations. The two tied comparisons needed no repairs. The skill justified why a 3 °C gap is excluded but 9 °C is attainable and why every pooled median from 2 to 3 m is possible. These results belong only to this version. We moved the five cases to development before testing the next reserve.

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
# cf44329
expected=26cabe60668c94bfacc7d055c51f927af539a5978a7e30948d7418f71f8cbe88
run_comparison equal22 3 expanded h52 h47 h48
run_comparison strict22 3 default h52 e3
run_comparison related22 3 expanded e3 h53

# 77ff90a
expected=ab6d14d47ae0f316655820950dce70bef4971d4ca816152fea709bccc59020c5
run_comparison paired22 3 expanded h52 h47 h48
run_comparison direct22 3 default h52 e3
run_comparison rate22 3 expanded e3 h53

# 22d975b
expected=befeae9bbeef0fc3c94aba0ee12825fafedd73241ec7452a3671535abacbe704
run_comparison sites22 3 expanded h52 h47 h48
run_comparison film22 3 default h52 e3
run_comparison recheck22 3 expanded e3 h53

# 87d5411
expected=c441bc2a48cc5f3db7cb24f8a8361c82310587e51e4ead8e037e331b9d5a651e
run_comparison plateau22 3 expanded h52 h47 h48
run_comparison thin22 3 default h52 e3
run_comparison controls22 3 expanded e3 h53
run_comparison fresh22 3 expanded h60 h61 h62 h63 h64

# 32e646f
expected=11e1de9f7942dc15a1b8d181d1b472a418b028eb4694c78cd3c98dcb38d61d4f
run_comparison readings22 3 expanded h52 h47 h48
run_comparison contact22 3 default h52 e3
run_comparison bounded22 3 expanded e3 h53
run_comparison new22 3 expanded h65 h66 h67 h68 h69
```
