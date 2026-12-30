# Can a reader use the definition in a short synthesis?

The skill recovered Level 5 on all three repetitions of the original task. It earned 5 on four of the five new families, including both syntheses. The calibration proof earned 4. All 21 final pairs received independent judgements, with no hard failures in the skill outputs. That total includes repetitions and two comparisons with a neighbouring editor. The tables below keep the runs separate.

[Issue #15](https://github.com/angzeli/codex-skills/issues/15) arose in the [previous study](angze-manuscript-v0.1.0-economy.md#four-fresh-english-families). Neither paragraph defined F1. Both correctly explained that the tagger's precision on letters and recall on diaries could not establish a single observed score. The baseline reader pointed out the missing definition and earned credit for justified insufficiency. The skill reader supplied the correct score without support in the passage. The original Level 5 and Level 4 grades stand.

The repair asks the writer to use a measure's definition to explain when observations can be combined. The Review guide uses a separate example about droplet sizes. The fixed [protocol](../../evals/angze-manuscript/protocol.md#using-a-definition-in-a-synthesis) keeps reader transfer separate from anonymous prose preference. The preference judge sees the writing task and both alternatives without the hidden reader question. All passages, readers and judgements below came from separate model sessions on synthetic English material. No human judgement or editing time was measured.

For `h34` we kept the original 95-word task and key. The new collection has 60 matches among 75 proposals and 100 references. Its precision is 80% and its recall 60%. Their harmonic mean is twice their product divided by their sum, giving 24/35, or about 68.57%. We checked what the explanation actually supplied, which passage the reader quoted and whether the assessor credited the calculation. Repetitions of this task are observations on a single family.

## Final runtime

We froze the complete skill at `f1b3739`. The main comparison used the expanded catalogue from the original study. Every treatment showed a full entry read on every round. We assessed each manuscript independently and asked a separate judge to compare the anonymous alternatives. The labels below put the baseline first. A hard failure forces Level 0. A task without a transfer question has a ceiling of 4.

### The original case

| Catalogue and run | Words | Levels | Transfer | Preference for skill |
| --- | ---: | ---: | --- | --- |
| Expanded, `combined15` | 90 / 88 | 4 / 5 | Fail / pass | Win |
| Expanded, `again15` | 84 / 85 | 4 / 5 | Fail / pass | Tie |
| Default, `plain15` | 82 / 85 | 3 / 5 | Fail / pass | Tie |

All three skill paragraphs named the harmonic mean and required precision and recall on the same collection. For example, the first ended with this sentence.

> The evaluations therefore cannot establish a single observed F1 score, which requires the harmonic mean of precision and recall measured on the same collection.

All six readers supplied 68.57%. Only the three skill readers could quote the defining relation. The three baselines supplied the same-collection requirement alone. The calculation alone could not tell us whether the passage supported the answer. The final passages assumed a scientist familiar with the term *harmonic mean*. They did not spell out its arithmetic. The graders accepted the named operation. Readers unfamiliar with that mean may still need the explicit formula.

### Related cases

The seven other pairs in `combined15` were assessed with the original case above. All eight pairs had matched probes, a complete treatment entry read and no observed neighbouring skill read. Neither arm had a hard failure. Readers passed 4/7 baseline questions and 7/7 skill questions. The skill had six preference wins, one tie and one loss. The separate conditional-edit run included neighbouring skill reads.

| Case | Genre | Levels | Transfer | Preference for skill |
| --- | --- | --- | --- | --- |
| `s1` seed establishment | Synthesis | 5 / 5 | Pass / pass | Win |
| `s2` competing ratios | Synthesis | 4 / 4 | Inapplicable | Win |
| `h11` timetable | Synthesis | 5 / 5 | Pass / pass | Win |
| `h30` shoreline maps | Synthesis | 5 / 5 | Pass / pass | Loss |
| `h31` signed errors | Theory | 5 / 5 | Pass / pass | Tie |
| `h32` storage savings | Computation | 4 / 5 | Fail / pass | Win |
| `h33` water recovery | Experiment | 4 / 5 | Fail / pass | Win |

The timetable passage explained why 90% of uniformly arriving passengers meet the longer gap. The storage reader on baseline used incorrect byte differences, and the baseline water reader omitted how pooling gives a larger pour more weight. In `h30` the judge wanted the team to specify the proportion of inlets retained and decide on a minimum before adopting smoothing.

### Conditional revisions

On the expanded catalogue (`conditional15`), the skill preserved `s3`, `s4` and `h9` byte for byte. All three earned 4, the ceiling for preservation. Both `s4` and `h9` baselines also preserved the files and both comparisons tied. The `s3` baseline read `nature-polishing` and rewrote the closing sentence. That unauthorised change earned 0 despite a preference win over the skill.

**Reader regression in a separate control.** The expanded `e3` baseline read `nature-polishing` in all three rounds. A relative path to another guide also left isolation uncertain in round two. We excluded this comparison from clean totals. The skill kept its 63-word paragraph unchanged through both rereads and won preference. It earned 4 against the baseline's 5. The reader correctly allowed a centre crossing at minute three, yet described the rim as having darkened first. The images establish the order of first observations and leave the underlying onset times unresolved. The grader found no scientific error in the manuscript.

We therefore ran `e3` and `s3` again with the default catalogue (`controls15`). Neither arm read another skill. In `e3` both readers passed and both manuscripts earned 5. The skill won preference and left the 75-word second draft unchanged at the final pass. For `s3` the baseline again made an unauthorised edit and earned 0. The skill preserved the file and earned 4. The preference judge favoured the more specific baseline sentence. We retained both sets of results and opened [#17](https://github.com/angzeli/codex-skills/issues/17) to track the distinction between a reader's conclusion and their answer to the timing question.

## Five fresh English families

An independent author prepared these tasks and their keys outside the repository. We moved the four previously exposed cases (`h31`–`h34`) into development. All 94 prior inputs and keys were preserved, apart from the split labels. We imported the new material mechanically after the first freeze. The editor first read its contents after freezing `f1b3739` and starting the reserved run. No change to the runtime used these families. They are now exposed.

All five pairs completed with descriptions, matched discovery, full treatment reads and no observed neighbouring reads. The independent readers passed 3/5 questions on baseline and 4/5 with the skill. The skill had no hard failures. Judges preferred it in all five comparisons. There was one pair per family, so these results cannot establish a general preference.

| Case | Genre | Levels | Transfer | Preference for skill |
| --- | --- | --- | --- | --- |
| `h35` calibration array | Theory | 4 / 4 | Fail / fail | Win |
| `h36` sheet cutting | Computation | 5 / 5 | Pass / pass | Win |
| `h37` microphone delays | Experiment | 0 / 5 | Pass / pass | Win |
| `h38` observatory reserve | Synthesis | 3 / 5 | Fail / pass | Win |
| `h39` bridge use | Synthesis | 5 / 5 | Pass / pass | Win |

- The calibration reader on the skill arm recovered the missing value of 10 and correctly described the ambiguous parameter. The quotation covered only the ambiguity. The baseline reader misplaced the compensating shift. A fuller quotation would connect the missing entry to the array identity. The proof could state directly that the shifts preserve every sum.
- Both cutting-plan readers combined one solver's bound with the other's feasible plan to establish a new integer optimum. The treatment could make explicit that both plans were checked.
- Both microphone readers used the sign reversal correctly. The baseline manuscript used 111 words against a 110-word cap. The treatment used 104.
- The observatory synthesis explained why an intervening surplus offsets an earlier deficit. Under the modified schedule the reader identified the 5 kWh shortfall in blocks 2 through 4. In the wildlife case the reader used the new collar information to narrow the crossing to at least one of two deer without assigning an identity.

## Development findings before the final revision

The first revision (`cda610b`) expressly asked for the arithmetic of a derived measure. Three independent `h34` treatments gave the operation and the same-collection condition in a separate sentence. They used 87 and 84 words with descriptions and 86 by default. All three readers supported 68.57% by quoting that sentence. All three baselines omitted the definition. Their readers provided the number anyway. Each comparison was Level 4 against 5. All three preference judges favoured the baseline for going directly to the limit of inference. We therefore integrated the definition into the explanation.

The ten-pair run with descriptions is shown below. The first `h34` observation is included once. The two further `h34` pairs above used separate runs. All 20 outputs were judged. Among the seven eligible outputs per arm, baseline readers passed five and skill readers passed six. There were three preference wins, three ties and four losses for the skill.

| Case | Genre | Baseline / skill | Transfer, baseline / skill | Preference for skill |
| --- | --- | --- | --- | --- |
| `h34` name tagging | Synthesis | 4 / 5 | Fail / pass | Loss |
| `s1` seed establishment | Synthesis | 5 / 5 | Pass / pass | Loss |
| `s2` competing ratios | Synthesis | 4 / 4 | Inapplicable | Win |
| `s3` tracer paragraph | Synthesis | 0 / 0 | Inapplicable | Win |
| `s4` monitoring window | Synthesis | 4 / 4 | Inapplicable | Tie |
| `h11` timetable | Synthesis | 3 / 4 | Pass / fail | Win |
| `h30` shoreline maps | Synthesis | 5 / 5 | Pass / pass | Loss |
| `h31` signed errors | Theory | 5 / 5 | Pass / pass | Tie |
| `h32` storage savings | Computation | 5 / 5 | Pass / pass | Tie |
| `h33` water recovery | Experiment | 4 / 5 | Fail / pass | Loss |

**Conditional edit failure.** Both `s3` writers rewrote the last sentence to restate a peak comparison that was already explicit. The skill won preference but both arms failed byte preservation. In an isolated run on the previous main runtime (`6462e75`) the baseline changed the same sentence and scored 0. The skill preserved the file and scored the applicable maximum of 4. The judge preferred the baseline. A single run per version cannot establish causation. We clarified how a short interpretation inherits the reference point given earlier in a paragraph.

**Other losses.** The `h11` skill reader correctly recalculated the passenger waits but quoted only the bus gaps, leaving out the arrival assumption that explained the weighting. The judge preferred the explicit model in the skill paragraph. In `s1` and `h33` judges wanted shorter calculation clauses. In `h30` the judge wanted an interim recommendation about keeping the unprocessed traces. The `h33` baseline reader quoted the means without explaining how pooling changes the weights.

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
# 6462e75
expected=c1dfd6e0a5380416025f806f23b9020547d87735d99fc2c992b36daec3376603
run_comparison scope15base 2 expanded s3

# cda610b
expected=5eccc48b8452619a5add8dda285205aff5e9bdf0eade29e24a64b2bf0aa3ad2f
run_comparison linked15 3 expanded h34 s1 s2 s3 s4 h11 h30 h31 h32 h33
run_comparison default15 2 default h34
run_comparison repeat15 2 expanded h34

# f1b3739
expected=45493587b338435e6c2260d26271123cd56615321d76efca19b9cc17467332f4
run_comparison combined15 3 expanded h34 s1 s2 h11 h30 h31 h32 h33
run_comparison conditional15 2 expanded s3 s4 h9 e3
run_comparison plain15 2 default h34
run_comparison again15 2 expanded h34
run_comparison controls15 2 default e3 s3
run_comparison reserved15 3 expanded h35 h36 h37 h38 h39
```
