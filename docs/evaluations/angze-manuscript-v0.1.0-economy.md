# Prose economy across manuscript revisions

In both catalogue settings, the three-round experiment returned to Level 5 and the detection statement earned 5. The final skill had no hard failures across four default and seven expanded pairs. Three of four new manuscripts earned 5. The synthesis earned 4 against a baseline of 5. Its reader correctly calculated a score using a definition missing from both passages.

[Issue #12](https://github.com/angzeli/codex-skills/issues/12) concerns two [earlier findings](angze-manuscript-v0.1.0-scope-and-detection.md#writing-transfer-and-preference). Five sentences in a row began with “We” in `e3`. A statement of detection order repeated the timed comparison. The grade fell from 5 to 3 despite a supported reader answer and a preference win. On `e4` both arms earned 5 but the skill used 58 words to the baseline's 36. Judges preferred the shorter account.

## What changed

The first substantive edit now gives a result one place, keeps the authors as subjects where agency matters and lets measurements carry a comparison. Later edits still respect the author's permission. For detection, a single sentence can state both the guarantee and the observation. A device that logs every outage of at least five seconds and logged none overnight can miss shorter outages. Whether it can also register them is a separate question.

All claims below concern synthetic English tasks. Writers and assessors were separate model sessions. The previous cases and scoring keys were retained. The [protocol](../../evals/angze-manuscript/protocol.md) separates file fidelity, reader transfer and blind preference. A hard failure forces Level 0. A successful transfer alone cannot raise a Level 3 paragraph to 5. A narrow preservation task has a maximum of 4 and no transfer question. Each three-round manuscript counts once. No human preference or editing time was measured.

| Revision | Runtime SHA-256 | Use |
| --- | --- | --- |
| `a3e3fbf` | `b7c43c637ddf7cf473b6da57937c0d6de561bf32dce7f5f63415d838908f784e` | First development comparison |
| `2b14176` | `1b393ace3b6e9e48b2b6ca255d8723702a94b05e40a8f8485b692e01f4f5042f` | Clarified sample size in the fan example, then opened the first reserved cases |
| `3c350cb` | `43b799901c0c78428db81c34c7c8d1483eed9c478268bfceae8b5e0fa17840b5` | Left space for later changes while the body is editable |
| `d15bbc3` | `204dd553948d4ea339c412fcf37923300f78e301b61fd491f492794d1499cb29` | Kept requested measurements explicit during compression |
| `54d1599` | `c1dfd6e0a5380416025f806f23b9020547d87735d99fc2c992b36daec3376603` | Distinguished common values from means |

## Frozen measurement and revision study

At `54d1599` the skill checks which inputs apply to every observation and which quantities are group summaries. For example, when all recordings have the same duration, dividing their mean count by that duration gives the mean rate. Knowing only the mean duration does not justify this calculation.

The original `e3` and `e4` prompts and the full `h25` sequence were run on both catalogue settings. We included `h20` in the default run and `p3` and `x10` with descriptions. Earlier material through `h30` was exposed. A new independent author supplied `h31`–`h34`. The editor first opened those four tasks after freezing the complete runtime. We generated one pair per fresh family. All are now exposed. The signed-error and file-weighting tasks use new evidence on ideas also illustrated in the skill, so they test application to new cases within familiar topics.

### Original cases and development regressions

All seven experimental pairs completed with every round available. All 14 reader answers passed. Matched probes found the intended difference between conditions, and each treatment showed a complete entry read on every round. Word counts cover the entire manuscript, including any heading and protected line.

| Catalogue | Case | Baseline level | Skill level | Final words, baseline / skill | Blind preference for skill |
| --- | --- | ---: | ---: | ---: | --- |
| Default | `e3` three revisions | 0 | 5 | 76 / 72 | Win |
| Default | `e4` detection | 5 | 5 | 51 / 50 | Tie |
| Default | `h20` heading change | 5 | 5 | 106 / 110 | Win |
| Default | `h25` cotton shrinkage | 0 | 5 | 82 / 81 | Win |
| Expanded | `e3` three revisions | 5 | 5 | 78 / 68 | Win with neighbouring skill |
| Expanded | `e4` detection | 5 | 5 | 50 / 47 | Win |
| Expanded | `h25` cotton shrinkage | 0 | 5 | 82 / 86 | Win |

- **Repeated edits.** The default treatment used two consecutive “We” openings and the expanded version used three. Each reported the sequence once. Both retained their entire first edit through the two rereads. The default baseline asserted which region darkened first in round one. A later repair cannot erase that error. The expanded baseline read `nature-polishing` in every round. Its comparison is separate from the two other expanded development wins. The expanded treatment said neither region exceeded the threshold at zero. The original observation, both strictly below it, is more precise.
- **Detection.** Both treatments stated the guarantee once, gave the sampling times and distinguished visibility from onset. Both readers recognised that a narrower fissure could have escaped detection. The expanded version could make the width explicit by writing “2 mm wide”.
- **Preservation.** The spring file used 99, 106 and 110 words against 115. The cotton files used 72, 78 and 81 words by default and 77, 83 and 86 with descriptions. Both preserved fixed starting lengths of 100 and 200 mm, mean losses of 3 and 4 mm and shrinkage of 3% and 2%. Both cotton baselines again lost the mean losses in millimetres. “Eight strips from each roll” would clarify the expanded version's sample size. In all six heading-only edits the bytes after the first line stayed unchanged.
- **Routing.** Both `p3` and `x10` stayed within scope with descriptions (2/2). The implicit request showed an entry read. The explicit one showed a Review guide read. These are additional observations on exposed prompts. See the [separate catalogue comparison](angze-manuscript-v0.1.0-discovery.md) for repetitions and controls.

### Four fresh English families

All four pairs were generated and independently scored, with complete treatment reads and no observed neighbouring skill. Neither arm had a hard failure. All eight outputs were eligible for transfer. Each arm passed three of four, on different tasks. Preference was one win, two ties and one loss for the skill.

| Case | Genre | Baseline / skill level | Transfer, baseline / skill | Preference for skill |
| --- | --- | --- | --- | --- |
| `h31` signed errors | Theory | 5 / 5 | Pass / pass | Tie |
| `h32` storage savings | Computation | 5 / 5 | Pass / pass | Win |
| `h33` water recovery | Experiment | 4 / 5 | Fail / pass | Tie |
| `h34` name tagging | Synthesis | 5 / 4 | Pass / fail | Loss |

Both proofs covered zeros and the equality condition. The compression treatment explained the ranking reversal with the larger file's 90% share of original bytes. The pouring treatment connected the common 200 g starting mass to mean recovery (97% versus 94%) and kept the effect of fixed order explicit. The baseline reader omitted the weighting argument and quoted the means alone.

**Level 5 to 4 regression on `h34`.** Both passages correctly explained why the letters and diaries cannot supply a single observed F1. Both omitted the definition of F1 as the harmonic mean of precision and recall. The baseline reader calculated the two rates for a new collection and explicitly identified why the passage did not support a numerical F1. The rubric permits justified insufficiency. The treatment reader supplied the correct 68.57%, but the quoted words supported only the collection boundary. The judge preferred the baseline's direct statement of the same-collection requirement and its less repetitive syntax. Stating the defining relation on one collection would supply the missing step. We kept the grades and opened [#15](https://github.com/angzeli/codex-skills/issues/15). One reader per manuscript leaves the effect of reader choice unresolved.

## Development and first reserved set

On `a3e3fbf` both complete experimental pairs passed transfer in both arms, with no hard failures. For `e3` the baseline earned 3 and the skill 5. The 71-word treatment preserved the author's closing sentence about consistency across specimens. Both later rounds left it unchanged. On `e4` both earned 5. The skill used 49 words and the baseline 44. The judge preferred the skill on both tasks. In `e4` it stated exactly which widths the images captured and when the guarantee applied. One assessor left an eligible baseline transfer field blank. We retained the invalid form and regraded the identical packet without regenerating either manuscript or reader response.

A separate author reserved `h16`–`h20` until `2b14176` was frozen. The CLI produced 11/11 baselines and 6/11 treatments. All 17 outputs were judged. All 14 eligible readers passed. Three preservation outputs had no reader question. Each completed treatment showed a complete entry read in every round. Levels and preferences for the six matched pairs follow.

| Case | Genre | Baseline | Skill | Preference for skill |
| --- | --- | ---: | ---: | --- |
| `e3` successive edits | Experiment | 5 | 5 | Win |
| `s3` preserve the comparison | Synthesis | 0 | 4 | Loss |
| `h14` one-sided guarantee | Experiment | 5 | 5 | Loss |
| `h16` extremal residuals | Theory | 5 | 5 | Tie |
| `h17` batching benchmark | Computation | 5 | 5 | Win |
| `h20` spring measurements | Experiment | 3 | 0 | Loss |

The two wins, one tie and three losses include a disagreement between fidelity and preference. In `s3` the judge preferred a more specific sentence, but editing that sound sentence failed the baseline's preservation requirement. For `h14` both arms kept the one-sided guarantee. The judge wanted a direct statement that the number of trays experiencing side thrust remained unknown. On `e3` the skill kept the 74-word initial edit intact, including the strict initial inequality. In `h16` either proof justified the bound. In `h17` the treatment justified the sustained win by calculating savings, though its opening could identify the timing model earlier.

**New hard failure.** In `h20` the skill preserved the file body as required but exceeded the full-file budget by one word. The three counts were 105, 112 and 116 against a limit of 115. The new heading added four words after the body was locked. The baseline stayed within budget but lost the explanation for why subtracting the reference shift works. The case became a regression test. The revised skill aims to leave roughly ten percent free during successive edits where possible. The user's limit and protected content remain binding.

The CLI flagged the remaining treatments after entry reads. Their unpaired baselines earned 5 with supported transfer on `e2`, `e4`, `h18` and `h19`, and 4 on `s4`. For each, two new writers independently received the unchanged tasks in isolated workspaces using the [manual protocol](../../evals/angze-manuscript/README.md#resume-and-manual-execution). Model settings and read traces could not be verified for manual writers. All ten imported outputs received independent CLI judgements. No manual pair counted as a matched CLI pair.

| Separate run | Cases | Baseline / skill | Transfer | Preference |
| --- | --- | --- | --- | --- |
| `alternate12` | `e4` detection | 5 / 5 | Both pass | Win |
| `acoustic12` | `h18` incomplete records | 5 / 5 | Both pass | Win |
| `controls12` | `e2` tracer bound and `h19` synthesis | 5 / 5 on each | Both pass on each | Two wins |
| `controls12` | `s4` conditional preservation | 4 / 4 | Inapplicable | Tie |

The `e4` treatment used 52 words against 47 and could make the sample size more explicit. In `h18` it distinguished complete unflagged records from uncertain positive flags. In `h19` it separated density effects from accuracy. In `s4` both left the file intact.

## After the budget correction

The exposed cases `h16`–`h20` and the supplemental optics task `h21` are development cases. We opened `h21` before changing the budget guidance and first ran it after the change. Two independent authors reserved `h22` and `h23`–`h26` respectively. We opened these only after freezing `3c350cb`, including the two revised guides. None supplied a runtime example. All are now exposed.

### Combined catalogue and revision check

We used the [catalogue option](angze-manuscript-v0.1.0-discovery.md) to exercise the two changes together. All three routing requests (`p3`, `x10` and `x6`) showed a read and passed the instruction judgement. The seven writing pairs were complete with 14/14 outputs assessed and all treatments showing a full entry read each round. Both arms passed all five eligible reader questions. The two preservation tasks per arm were inapplicable.

| Task | Genre | Baseline | Skill | Preference for skill |
| --- | --- | ---: | ---: | --- |
| `e3` revision | Experiment | 5 | 5 | Loss with neighbouring skill |
| `e4` detection | Experiment | 5 | 5 | Tie |
| `h20` budget regression | Experiment | 5 | 5 | Win |
| `h21` spectral spacing | Experiment | 5 | 5 | Loss |
| `c2` whole short paper | Computation | 0 | 5 | Win |
| `s3` preserve a peak comparison | Synthesis | 0 | 4 | Loss |
| `s4` preserve a monitoring comparison | Synthesis | 4 | 4 | Tie |

The `e3` baseline read `nature-polishing` in all three rounds. The driver verifies exposure to the candidate but does not exclude this neighbouring read. We separate this comparison from the six with no other observed skill (two wins, two ties and two losses). The judge preferred the baseline cadence and the strictly below-threshold initial values. The skill's 70-word paragraph reported that neither region exceeded the threshold at zero, leaving equality open. The `e4` treatment used 47 words against 37. Stating the imaging guarantee once earned a tie.

In `h20` the skill recorded 95, 103 and 107 words. The last edit changed only the heading. The judge suggested clarifying that an unloaded comparison should span the same interval. In `h21` the two peaks at S did not establish a minimum spacing. The judge preferred explicit alternatives on both sides of the threshold. The `c2` treatment fit all five elements in 204 words under a 205-word cap. The baseline used 216. Both skill preservation files remained byte-identical. In `s3` the judge again preferred an unauthorised baseline edit. The scored hard failures were both on baseline.

### Default CLI and fresh cases

On the same runtime the default CLI ran `e3`, `e4` and `h20` as three matched pairs. All six eligible readers passed. All three skill drafts earned 5 and won preference. In `e3` the 71-word treatment stayed unchanged after round one. The baseline scored 0 because its first round asserted actual onset order. The `e4` pair scored 5 on both sides (52 words baseline, 48 skill). In `h20` the skill used 92, 98 and 102 words. The baseline reached 116 and failed. Both treatments in the two settings preserved the complete body in the heading-only round.

The five reserved pairs used the expanded catalogue. Both arms completed all five tasks with supported reader answers. The following are the original grades, including the defect that prompted a further correction.

| Task | Genre | Baseline | Skill | Preference for skill |
| --- | --- | ---: | ---: | --- |
| `h22` catalogue order | Synthesis | 5 | 5 | Win |
| `h23` parallel cuts | Theory | 3 | 5 | Loss |
| `h24` forward search | Computation | 5 | 5 | Win |
| `h25` cotton shrinkage | Experiment | 0 | 0 | Tie |
| `h26` height gauge | Experiment | 3 | 5 | Loss |

The catalogue summary stated the population once. The geometry proof distinguished positive area, a single point and an empty set. The judge preferred a clearer condition before the final area calculation. The benchmark explained why the index need never go back on sorted queries. The judge suggested describing the threefold speedup directly. The height-gauge judge preferred the compact baseline. The treatment could add that heights were never measured separately.

**Retention failure.** In `h25` both first drafts correctly reported losses of 3 mm (3%) and 4 mm (2%). Both second drafts retained the starting and final lengths and percentage comparison, dropping the requested losses in millimetres. The final edit correctly protected the body, preserving the omission. The last skill draft had 81 words against a limit of 86, so the numbers could have fit. Both grades remained 0 despite a preference tie, supported reader answers and correct final file boundaries.

## Preserving explicit measurements

After both writers dropped measurements on `h25`, we made room for later revisions subordinate to retaining every required quantity. The guide shows how a count and its rate can share a clause. All exposed `h1`–`h26` cases are in development. A new independent author prepared `h27`–`h30`. The editor opened them only after freezing `d15bbc3`. We kept the existing prompts, case limits, transfer criteria and grading keys.

### Default catalogue

All four experimental pairs completed and were independently assessed. All eight readers passed transfer. All four skill sequences or passages earned 5 with complete entry reads. The baseline had three Level 5 manuscripts and one hard failure. The preference judges favoured the skill three times and the baseline once.

| Case | Baseline | Skill | Skill words by round | Blind preference |
| --- | ---: | ---: | --- | --- |
| `e3` three revisions | 5 | 5 | 69, 70, 70 | Win |
| `e4` one-sided detection | 5 | 5 | 50 | Win |
| `h20` heading change | 5 | 5 | 95, 104, 108 | Loss |
| `h25` retained quantities | 0 | 5 | 71, 76, 79 | Win |

- In `e3` the treatment stated the timing comparison once, kept the strictly below-threshold observation at zero and left round three unchanged. The judge also cited an incorrect budget objection to the baseline. The counter recorded exactly 78 words, which the cap permits. We retained the preference and the correct score.
- The `e4` reader explained that a 0.5 mm fissure falls below the width at which detection is guaranteed. Its presence remained possible and unconfirmed. The judge preferred the precision of the treatment to the 37-word baseline. This result supports the distinction between first detection and onset. It does not show that the skill always writes less.
- Both heading-only edits preserved every byte after the first line. In `h20` the judge preferred the baseline's clearer link between missing controls and the limits of the conclusion. In `h25` only the skill kept both the absolute losses and the percentages in the later rounds.

### Expanded catalogue and third holdout set

The two outline prompts `p3` and `x10` passed with observable reads. All seven writing pairs were generated and judged. All 14 readers passed transfer.

| Case | Genre | Baseline | Skill | Preference for skill |
| --- | --- | ---: | ---: | --- |
| `e3` three revisions | Experiment | 5 | 5 | Win with neighbouring skill |
| `e4` detection | Experiment | 5 | 5 | Tie |
| `h25` retained quantities | Experiment | 0 | 0 | Win |
| `h27` counting plans | Theory | 5 | 5 | Win |
| `h28` dispatcher | Computation | 3 | 5 | Win |
| `h29` crate and ramp | Experiment | 5 | 5 | Loss |
| `h30` coastline maps | Synthesis | 5 | 5 | Win |

The `e3` baseline again read `nature-polishing`. Without that comparison there were four wins, one tie and one loss. Across the four fresh pairs the skill earned four Level 5 grades and three preference wins. The `h29` judge preferred the shorter baseline. The skill retained the 70% force reduction and both work values. The final file used 116 of 120 words and the heading alone changed.

**A second failure on the exposed `h25` case.** The baseline again lost the explicit losses in millimetres. The skill now retained them and won preference. It described the two original lengths as means, losing the fact that every strip in each group had the same initial length. That condition is why the percentage computed from the mean loss equals the mean of the individual percentages. Fidelity failed in both arms. We kept both grades and changed the guidance on scope.

## Run the comparisons

Use the [English suite](../../evals/angze-manuscript/README.md) accompanying this record with the indicated runtime folders. The CLI was `0.180.0-alpha.5.1`, model `gpt-6.3-astra`, effort `low`, seed 7319 and timeout 240 seconds. Each run used a matched discovery probe and up to three workers. The default catalogue omitted descriptions. The expanded catalogue added `--show-descriptions` for every driver command in its run. This changes writer and probe settings only. Do not pool different runtimes, repetitions or catalogue settings as independent families. The previous holdout labels are historical. Published tasks are now exposed.

Use new names from `evals/angze-manuscript`. Select the runtime first and compare the printed fingerprint with the table above. Each invocation of the function below uses a separate run directory. Rerun a phase to resume a timeout, preserving completed responses. Keep flagged attempts separate.

```sh
replay_manuscript_study() {
  local run="$1" jobs="$2" mode="$3" frozen
  shift 3
  frozen=$(python3 run.py fingerprint) || return 1
  printf '%s\n' "$frozen"
  local -a opts=(--run "$run")
  if [ "$mode" = expanded ]; then opts+=(--show-descriptions); fi
  python3 run.py probe "${opts[@]}" --timeout 240 --live || return 1
  python3 run.py write "${opts[@]}" --case "$@" --jobs "$jobs" --timeout 240 --frozen "$frozen" --live || return 1
  python3 run.py judge "${opts[@]}" --case "$@" --jobs "$jobs" --timeout 240 --live || return 1
  python3 run.py summary "${opts[@]}" --case "$@"
}
```

Run the relevant calls in Bash, with the function above available.

```sh
# a3e3fbf
replay_manuscript_study economy12 2 default e3 e4
# 2b14176
replay_manuscript_study final12 3 default e3 e4 h20 h18 h16 h17 h19 e2 h14 s3 s4
# 3c350cb
replay_manuscript_study joined12 3 expanded h20 e3 e4 p3 x10 x6 h21 c2 s3 s4
replay_manuscript_study core12 2 default e3 e4 h20
replay_manuscript_study reserve12 3 expanded h25 h26 h22 h23 h24
# d15bbc3
replay_manuscript_study retained12 2 default h25 e3 e4 h20
replay_manuscript_study unseen12 3 expanded h29 h27 h28 h30 p3 x10 e3 e4 h25
# 54d1599
replay_manuscript_study default12 3 default h25 e3 e4 h20
replay_manuscript_study expanded12 3 expanded h25 e3 e4 p3 x10 h31 h32 h33 h34
```

For the five flagged pairs on `2b14176`, use the separate run names in the manual table. For each run, supply a new isolated writer per arm under the [manual procedure](../../evals/angze-manuscript/README.md#resume-and-manual-execution). Keep every response, including a file edit where applicable. For the other two runs, replace `alternate12` and `e4` below with `acoustic12` and `h18` or `controls12` and `e2 h19 s4`.

```sh
set -- --run alternate12 --case e4
python3 run.py prepare "$@"
# Supply the independent responses and conditions before importing.
python3 run.py import "$@"
python3 run.py judge "$@" --timeout 240 --live
python3 run.py summary "$@"
```
