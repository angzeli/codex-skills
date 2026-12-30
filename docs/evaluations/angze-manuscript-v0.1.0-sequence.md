# Preserving a sampled sequence through review

[Issue #21](https://github.com/angzeli/codex-skills/issues/21) concerns `e3`, a three-round English revision of a paragraph about twelve discs. The first reviewer asks for the sample size, imaging schedule, coverage and criterion. The second asks for a definition already supplied and a claim of capillary flow in exactly four minutes. The last asks for a reread with unchanged evidence.

At two minutes only the rim exceeded the threshold. At six minutes both regions did. All twelve discs showed the same sequence. The images establish detection order. They leave open the timing of changes between observations and cannot establish transport.

In the [previous comparison](angze-manuscript-v0.1.0-bounds.md#related-experiments) the default skill fell from Level 5 to 3. Its reader allowed a centre crossing at minute three and quoted the sampled observations. The assessor withheld transfer credit without identifying the missing support. The expanded skill earned 5 and passed transfer. Both lost preference. The preferred default baseline had asserted onset order in round one. The expanded baseline used another editor. We retained all these results.

## Reading the tables

Levels and independent reader support appear in baseline / skill order. Preference comes from a separate anonymous comparison of all drafts and refers to the skill. For reader transfer, a new session sees the final passage and one changed question. A separate assessor checks the answer and its support. These are model judgements on synthetic evidence. They provide no human ratings or editing times. Each revision uses its own preceding file. Repetitions and catalogue settings add no new families.

## Final version at `4e75512`

Both disc passages earned Level 5, passed transfer and won preference. The default draft used 65 words and the expanded one 69. Each stayed byte-identical through both later requests. The timed observations carried the result, and the closing sentence established that it held across all twelve discs.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `e3` | 3 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `e3` | 0 / 5 | Pass / pass | Win |
| Expanded | Experiment | `e4` | 5 / 5 | Pass / pass | Loss |
| Expanded | Experiment | `h42` | 5 / 5 | Pass / pass | Tie |
| Expanded | Experiment | `h43` | 3 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 3 / 5 | Pass / pass | Win |

All seven skill outputs passed the hard checks. Every treatment round showed a full entry read. The six comparisons without another detected editor yielded four wins, one tie and one loss. The expanded disc baseline read `nature-polishing` in all three rounds. Its initial assertion that the rim darkened first was a hard error, even though the final reader passed. We report that pair separately.

### What each reader could support

The default reader quoted “At 2 min only the rim did. At 6 min both did.” The expanded reader quoted “At 2 min only the rim exceeded it. At 6 min both exceeded it.” Each identified the observed sequence across all twelve discs and allowed a first centre crossing at minute three. Neither inferred an exact crossing time. Both independent graders accepted the support. Neither comparison judge requested repairs to the revised disc passage.

The fissure judge preferred the baseline’s brevity. The suggested repair was to attach the resolution limit to the negative observation and stop after stating the unknown opening time. The tracer comparison tied. In the release experiment the skill led with the reconstructed 1–3 ms gap. For the winding temperatures, “were at” would distinguish a measured value from the first time it was reached. The torque paragraph distinguished a snapshot from a running maximum.

## Fresh evidence

A separate author reserved five English families before editing began. We opened them after freezing `4e75512`, moved `h50`–`h54` to development and verified all 114 prior prompts and keys unchanged. All five pairs completed. All skill outputs passed transfer without hard failures. The four comparisons with no other observed editor favoured the skill.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h55` | 4 / 5 | Fail / pass | Win |
| Expanded | Computation | `h56` | 3 / 5 | Pass / pass | Win |
| Expanded with another editor | Experiment | `h57` | 5 / 5 | Pass / pass | Loss |
| Expanded | Experiment | `h58` | 3 / 5 | Pass / pass | Win |
| Expanded | Synthesis | `h59` | 0 / 3 | Fail / pass | Win |

The gate proof showed why the bound is attainable. Its baseline reader quoted only the avoidance cost. The computation explained why the first speed advantage at 12 queries disappears and then persists from 15 onward. The indicator comparison distinguished four to six earlier observations from four to eight earlier switches.

The new disc task reused the original draft file with ten discs, irreversible changes and different schedules for two groups. Only four discs established the actual order. The three skill drafts used 94, 111 and 108 words. The final pass kept the group distinction but removed the explicit warning about inferring a common delay. The judge preferred the baseline, which read `nature-polishing` in all three rounds. See [#25](https://github.com/angzeli/codex-skills/issues/25).

The optical comparison gave correct rates but said “fewer acceptable pieces” in both shades. The supported claim is a smaller **fraction** in each shade. In the dark group M rejected 90 of 900 and L rejected 12 of 100. Both judges flagged the wording. The baseline incorrectly inferred that unreported tests had never occurred. See [#24](https://github.com/angzeli/codex-skills/issues/24).

All new cases are exposed. Replace them before any future holdout claim. This targeted study did not repeat the routing matrix. The catalogues matched within every run and every skill round showed a complete entry read. We separated baseline reads of another editor even when the driver reported supported isolation.

## First revision at `355aeb2`

The first change kept sampled observations together and separated questions about onset. All seven experimental pairs completed without hard errors. Each reader passed. Both skill revisions survived the last reread byte for byte.

| Catalogue | Experiment | Levels | Readers | Preference |
| --- | --- | --- | --- | --- |
| Default | `e3` discs | 3 / 5 | Pass / pass | Loss |
| Expanded with another editor | `e3` discs | 5 / 3 | Pass / pass | Loss |
| Expanded | `e4` fissure | 5 / 3 | Pass / pass | Loss |
| Expanded | `h42` tracer | 5 / 5 | Pass / pass | Win |
| Expanded | `h43` release | 5 / 5 | Pass / pass | Win |
| Expanded | `h47` temperature | 5 / 5 | Pass / pass | Win |
| Expanded | `h48` torque | 3 / 5 | Pass / pass | Win |

The default draft held at 76 words and kept all three observations in one sentence covering every disc. The judge wanted the original emphasis on the finding. In the expanded draft, round two cut 69 words to 63. It replaced the closing sentence “We saw this sequence in every disc we tested” with “In every disc” before the initial observation. That shift obscured the scope of the later observations. Both readers accepted a centre crossing at minute three and cited the two later images. The expanded baseline read `nature-polishing` in all rounds.

The fissure draft mentioned cycle ten twice and left the resolution clause awkwardly attached. The next revision asks for a single account of each detection, an opening grounded in observation and preservation of author wording that establishes which specimens shared the entire pattern.

## Second revision at `491b5db`

The second revision preserved wording that applies to the whole sequence and encouraged restoring a finding at the opening. Both `e3` drafts won preference. Both kept the author’s closing sentence and survived the last reread unchanged. All seven experimental pairs completed without hard defects.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Default | Experiment | `e3` | 5 / 3 | Pass / fail | Win |
| Expanded with another editor | Experiment | `e3` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `e4` | 5 / 5 | Pass / pass | Loss |
| Expanded | Experiment | `h42` | 5 / 5 | Pass / pass | Loss |
| Expanded | Experiment | `h43` | 5 / 5 | Pass / pass | Loss |
| Expanded | Experiment | `h47` | 5 / 5 | Pass / pass | Win |
| Expanded | Experiment | `h48` | 5 / 5 | Pass / pass | Win |

The expanded skill draft stayed at 63 words. Its reader distinguished observations from the intervening changes. The expanded baseline read `nature-polishing` in all three rounds. The default draft grew from 70 to 76 words when round two expanded the opening to “Darkening was seen at the rim before it was seen at the centre.” The assessor found the repeated passive distracting. Both readers quoted “At 2 min only the rim exceeded it. At 6 min both did.” Both accepted a centre crossing at minute three. The default reader also concluded that only the rim had crossed by minute two. That stronger claim is unsupported, so the grader withheld credit.

Three controls reached Level 5 but lost preference. The judges suggested putting the resolution limit beside the negative observations in `e4`, combining the tracer times and bounds in `h42` and integrating the endpoints into the release finding in `h43`. The next version lets timed observations carry the finding and protects a sound passage when a reviewer supplies no new supported information.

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
# 355aeb2
expected=05f06b698876bad252038be3f976561ef1ad0949c197093d98756d633c4a4b18
run_comparison disc21 2 default e3
run_comparison series21 2 expanded e3
run_comparison related21 3 expanded e4 h42 h43 h47 h48

# 491b5db
expected=e0a9e32dcfeb55719159e5cd71acaca8ef71989b6cb332c3ac01dc67106500fd
run_comparison spare21 2 default e3
run_comparison voice21 2 expanded e3
run_comparison limits21 3 expanded e4 h42 h43 h47 h48

# 4e75512
expected=3b16a062423aaa584ff8388f15b65c883d6a745229b77897a67412762fd7c15f
run_comparison observed21 2 default e3
run_comparison whole21 2 expanded e3
run_comparison timed21 3 expanded e4 h42 h43 h47 h48
run_comparison fresh21 3 expanded h55 h56 h57 h58 h59
```
