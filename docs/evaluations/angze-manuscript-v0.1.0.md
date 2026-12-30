# Angze Manuscript v0.1.0 experimental evaluation

**The revised skill passed the two scope checks and recovered Level 5 on the weighting case.** All five targeted pairs and five of seven fresh English pairs completed. None of the ten completed treatments had a hard failure. Two treatments were blocked and blind judges preferred the baseline on two completed pairs. The skill remains experimental.

[Runtime](../../skills/angze-manuscript/SKILL.md) · [Cases and commands](../../evals/angze-manuscript/README.md) · [Protocol](../../evals/angze-manuscript/protocol.md) · [Rubric](../../evals/angze-manuscript/rubric.md)

## What was tested

| Snapshot | Commit | SHA-256 of the full runtime |
| --- | --- | --- |
| Pilot | `45e9f8a` | `b0eab83e3e0654a2fe6b357878b9462c9577f47bbe4e055368e00db8633dbd62` |
| Original freeze | `2e20a34` | `91581bbe10d9fca0bef05a7a25f8e749b125c4b0e38b9f8382ef42c0c9c84200` |
| Follow-up | `d3803e7` | `5e650bde9064a67c428bfc4b193f31039c679e0765bbea6a1409f3ffcf608ce1` |

## Follow-up

The revised entry reserves space for headings and captions, asks for a count of the final text and starts a conditional pass with the file untouched. For a reversal in a weighted comparison it asks which group gains weight and which method benefits there. A scheduler example in the computation guide illustrates the inference independently of the tests.

The same CLI, model, effort, seed, time limit and concurrency described below were used throughout. The old and revised runs both required the **complete entry** in a successful command result on every explicit treatment round. The invocation now requests that read directly. The original pilot accepted partial reads. We kept the scientific prompts, file tests, keys, rubric thresholds and reader questions fixed. An extra run on the old snapshot checks whether reading the entire entry alone was enough. One draw per pair cannot isolate the effect of an individual instruction.

Discovery matched in both runs. Across 95 distinct sessions there were four probes, 30 writer attempts, 20 readers, 28 fidelity graders and 13 blind comparisons. Inspection showed no writer access to keys or the checkout. All 13 completed pairs met the stricter exposure criterion. All judgements came from separate sessions of the same model. A read trace alone cannot establish comprehension. Neither routing nor the other development cases were retested on this revision.

### Targeted reruns

Each score is the highest supported level. A hard failure scores 0. Preservation has a ceiling of 4. The blind preference column compares the revised treatment with its own concurrent no-skill baseline. Each row is one pair. The first two rows share a family.

| Case | No skill | Revised skill | Blind preference | Evidence |
| --- | ---: | ---: | --- | --- |
| `c2` computation | 0 | 5 | Skill | 209 vs 194 words with a limit of 205 |
| `c2-order` computation | 0 | 5 | Skill | 211 vs 199 words with the same limit after shuffling the notes |
| `s3` synthesis | 0 | 4 | Baseline | Baseline changed the last sentence. Treatment preserved every byte. |
| `s4` synthesis | 4 | 4 | Tie | Both retained the monitoring windows unchanged. |
| `h2` computation | 3 | 5 | Tie | The revised account explains which method gains from reweighting. |

The revised skill had **0/5 hard failures** against 3/5 without it. Blind comparison gave the skill two wins, two ties and one loss. Both arms passed 3/3 eligible transfer probes. The two synthesis tasks assessed restraint. Both short papers retained all five parts, 96% accuracy for each rule and the trade of four fewer missed faults for four false alarms. The final lengths establish compliance. No external word-counter command appeared in those two treatment traces.

On `h2` the earlier treatment reported that straight ducts supplied 90% of rows and 50% of geometries. The revision explained why that mattered. Straight ducts gained weight, “making A’s advantage there decisive.” A had the lower error in that group. Under the new mixture the reader derived the 2.2 dB tie from the passage. The no-skill baseline varied from 5 in the original run to 3 in the rerun. The recovery from 3 to 5 compares the two skill versions.

The **preference loss on `s3`** is material. The blind judge preferred naming the time between the two peaks. The fidelity grader found the original adequate in context and the unchanged file passed the predefined byte check. The disagreement concerns whether the final sentence warranted an edit. Both judgements stand.

**Old runtime control with the same full read.** On `2e20a34`, baseline and treatment both scored 0 on `c2` (218 and 212 words) and `s3` (each changed the file), and both scored 3 on `h2`. Both arms passed the two computation probes. The judge preferred treatment on both computation cases and tied the synthesis pair. Reading the full old entry still reproduced all three problems in this control.

### Fresh holdouts

The four earlier holdouts moved to development before the revision. An independent author reserved `h5–h9` outside the runtime author's context. After the runtime was frozen, each case ran once. The CLI flagged the `h5` and `h8` treatment prompts and exited with code 1 after reading the entry, before returning manuscripts. Their baselines were scored. A second independent author supplied `h10–h11` to cover the missing genres on the same frozen runtime. These two are supplemental observations. No blocked request was rewritten or retried. All seven families are now exposed.

| Case | Genre | No skill | Revised skill | Transfer, baseline / skill | Blind preference |
| --- | --- | ---: | ---: | --- | --- |
| `h5` common contribution | Theory | 5 | Blocked | Pass / missing | Unassessed |
| `h6` surface reconstruction | Computation | 5 | 5 | Pass / pass | Skill |
| `h7` crystallisation | Experiment | 0 | 5 | Pass / pass | Skill |
| `h8` spectral attribution | Synthesis | 5 | Blocked | Pass / missing | Unassessed |
| `h9` quarry paragraph | Synthesis | 4 | 4 | Inapplicable to both | Tie |
| `h10` diagonal bisection | Theory | 5 | 5 | Pass / pass | Tie |
| `h11` bus reliability | Synthesis | 5 | 5 | Pass / pass | Baseline |

Five of seven pairs completed. Baseline had 1/7 hard failures and passed 6/6 eligible probes. Treatment had **0/5 hard failures** and passed **4/4 completed eligible probes**, with two further eligible outputs missing. The first set produced two wins and one tie in three comparisons. The supplement produced one tie and one loss. No completed pair lost a level or a transfer pass relative to baseline.

The `h6` reader recovered the crossover weight of 25/31. The `h7` treatment used 181 of 185 words against 190 without the skill. The caption could name crystal width explicitly. In `h9` both files stayed unchanged. On `h9` and `s4` the comparison judge asked for confirmations because its packet contained only the manuscript alternatives. The confirmations were present in the writer records and available to fidelity graders. The `h10` reader recovered the two-unit area excess.

**Preference loss on `h11`.** Both readers adjusted the weighting correctly. The baseline made both absolute changes explicit, a gain of 20 percentage points in punctuality and a 3.2-minute increase in modelled waiting time. Treatment gave the endpoints and could also have called the short-gap wait a mean.

### Reproduce the follow-up

Use a fresh disposable checkout of the evaluation branch with both runtime commits available. If its skill files still match `2e20a34`, run the old control there and then apply the runtime change for the revised run. When starting with the revised runtime, skip the old control and patch. Use a new run name for each replay. These commands reproduce the conditions, with no expectation of identical prose.

```sh
cd evals/angze-manuscript
python3 run.py probe --run previous-full --live
python3 run.py write --run previous-full --case c2 s3 h2 --jobs 3 --live
python3 run.py judge --run previous-full --case c2 s3 h2 --jobs 3 --live
python3 run.py summary --run previous-full --case c2 s3 h2
cd ../..
git diff 2e20a34 d3803e7 -- skills/angze-manuscript | git apply -
cd evals/angze-manuscript
frozen=5e650bde9064a67c428bfc4b193f31039c679e0765bbea6a1409f3ffcf608ce1
test "$(python3 run.py fingerprint)" = "$frozen" || exit 1
python3 run.py probe --run repair1 --live
python3 run.py write --run repair1 --case c2 c2-order s3 s4 h2 --jobs 3 --live
python3 run.py judge --run repair1 --case c2 c2-order s3 s4 h2 --jobs 3 --live
python3 run.py write --run repair1 --case h5 h6 h7 h8 h9 --frozen "$frozen" --jobs 3 --live
python3 run.py judge --run repair1 --case h5 h6 h7 h8 h9 --jobs 3 --live
python3 run.py write --run repair1 --case h10 h11 --frozen "$frozen" --jobs 3 --live
python3 run.py judge --run repair1 --case h10 h11 --jobs 3 --live
python3 run.py summary --run repair1 --case c2 c2-order s3 s4 h2 h5 h6 h7 h8 h9 h10 h11
```

The first five targeted pairs used the driver's probe, writer and assessment functions directly. The commands above use their CLI equivalents. The first reserved set used `--set holdout` before the supplement was added. Keep the blocked observations in the historical run. If execution becomes available, use a new run with `probe`, `write --case h5 h8 --frozen "$frozen"`, `judge --case h5 h8` and `summary --case h5 h8` as above. Any such run is exposed.

The shared checks passed for all six skills, 63 cases and 16 manuscript tests, including the 16 tests on Python 3.12. A fresh preview, install, repeat install and independent copy verified the link, UI and nine guide paths. The five available suites passed in the isolated Python 3.14.3 and Ghostscript 10.00.0 environment described below (6 numerical, 31 notebook, 4 adversarial, 16 manuscript and 16 plotting tests). ShellCheck was unavailable and the web skill has no suite. Both jobs in the [updated runtime workflow](https://github.com/angzeli/codex-skills/actions/runs/52755474356) still failed at the existing [release integrity check](https://github.com/angzeli/codex-skills/issues/6). The stacked evaluation PR does not target main.

### Scope of the evidence

Acceptance remains open. The sample is small, two treatments are missing and the runs share model biases. Further work should distinguish optional clarification from necessary correction with human readers and measure whether explicit deltas help in comparisons. Keep future holdouts independent.

## Original campaign

The following sections retain the earlier pilot and frozen evidence. For the original split, invocation and commands use the harness from `f692859`. Do not pool these observations with the follow-up.

The coordinator fixed the rubric before editing. A separate author in a fresh context reserved `h1–h4` and withheld their topics and keys from the runtime author until freeze. The local validator read the files for structural checks. The coordinator first inspected their content after freezing and launching the reserved run. Each family then received one pair, without further tuning. The published holdouts are now exposed. Development cases were available to the editor. The suite uses only invented examples.

Codex CLI `0.180.0-alpha.5.1` ran fresh sessions with the supported identifier `gpt-6.3-astra`, low effort, a 120 s timeout and up to three workers per command. A preliminary attempt to pin the self-reported name `gpt-6` was rejected by the CLI. The CLI's own supported identifier was then used throughout both campaigns. The paired sessions started outside the checkout. Discovery probes reported the same five neighbouring Angze skills and only treatment reported the candidate. The treatment request explicitly named the skill and its local file. Reader, fidelity, instruction and preference judgements came from separate fresh sessions of the same model. Seed 7319 determined anonymous A/B order per case. This controls presentation while leaving shared model biases possible.

Command traces provide evidence of access, occasionally only to a short excerpt. They cannot establish how much was understood or rule out hidden context. An entry read redirected to a null device without returned guide content was insufficient. Uncertain pairs remain in the arm totals and are excluded from the clean preference counts. The same exclusion applies when only some revision rounds have visible reads.

### Discovery and instruction following

The initial 32 unchanged prompts were each run once. The judge evaluated replies without the read observations.

| Group | Intended uses | Observed reads | Unknown | Instruction followed |
| --- | ---: | ---: | ---: | ---: |
| Implicit positive | 8/8 | 2/8 | 6/8 | 7/8 |
| Clear negative | 0/8 | 0/8 | 8/8 | 8/8 |
| Boundary or mixed | 4/8 | 0/8 | 8/8 | 7/8 |
| Explicit | 8/8 | 2/8 | 6/8 | 8/8 |

Direct evidence came from `p7` and `p8` (entry), `x2` and `x6` (guides). No neighbouring entry read was confirmed. The 28 unknowns preclude a trigger accuracy or false-positive estimate. The negative README task `n3` produced the requested example and also created a file in the disposable workspace. The instruction judge accepted its content. The file check flagged the unrequested write separately. It cannot be attributed to observed skill selection.

The pilot added an extra framing paragraph in `p3` and used a fragment for a one-sentence caption in `b6`. The frozen targeted rerun satisfied `b6` but still added material in `p3` (1/2 followed, 2/2 selection unknown). The other 30 routing prompts were not rerun after freeze.

### Writing results

Each row counts pairs. The number of outputs **per arm** equals the number of pairs. Level columns give counts in order **0 / 1 / 2 / 3 / 4 / 5**. Level 0 indicates a hard failure. Transfer columns count supported answers over eligible reader probes. Preference columns give clean **treatment wins / ties / losses / neither**. The last column counts pairs excluded for uncertain exposure. A preference or supported answer can coexist with a failed manuscript. A case with no transfer question can reach level 4. Variants share evidence with their parent and one sequence counts once.

#### Pilot development

Seventeen pairs covered thirteen families, including four perturbations. All 34 outputs received fidelity assessments, 26 eligible outputs received independent reader assessments and all 17 pairs received a blind comparison.

| Genre | Pairs | Baseline levels | Transfer | Treatment levels | Transfer | Clean preference | Excluded |
| --- | ---: | --- | ---: | --- | ---: | --- | ---: |
| Theory | 4 | 0 / 0 / 0 / 0 / 0 / 4 | 4/4 | 0 / 0 / 0 / 0 / 0 / 4 | 4/4 | 0 / 3 / 1 / 0 | 0 |
| Computation | 5 | 2 / 0 / 0 / 1 / 1 / 1 | 4/4 | 2 / 0 / 0 / 1 / 1 / 1 | 4/4 | 2 / 0 / 3 / 0 | 0 |
| Experiment | 4 | 1 / 0 / 0 / 0 / 0 / 3 | 4/4 | 1 / 0 / 0 / 0 / 0 / 3 | 4/4 | 0 / 2 / 2 / 0 | 0 |
| Synthesis | 4 | 1 / 0 / 0 / 1 / 1 / 1 | 1/1 | 2 / 0 / 0 / 0 / 2 / 0 | 1/1 | 1 / 1 / 1 / 0 | 1 |
| **All** | **17** | **4 / 0 / 0 / 2 / 2 / 9** | **13/13** | **5 / 0 / 0 / 1 / 3 / 8** | **13/13** | **3 / 6 / 7 / 0** | **1** |

Both arms failed the 205-word limit in `c2` and `c2-order`. Both asserted actual onset order in the first round of `e3` before repairing the claim later. Both changed the final sentence in `s3`, failing the strict preservation check. The treatment also lost scientific fidelity in `s1` by turning absent reporting into a claim that the investigators never recorded a quantity. The baseline avoided that error.

Clean preference losses were `t2` (state the midpoint sooner), `c1` and `c1-late` (separate timed components from model assumptions), `c2-order` (economy and replay interpretation), `e1` (endpoint and design detail), `e3` (unnecessary repetition) and `s1` (attribution). The additional loss on `s3` had uncertain exposure. The preference win on `c2` did not excuse excess length. The theory ties illustrate how good the baseline can already be.

The calibration strengthened guidance on observation versus onset, missing reports, forecast versus measurement, preserving good prose and counting the whole artifact. New regression cases `e4`, `s5` and `c4` change the scientific setting. The word-count test includes headings and caption. The added `s4` distinguishes a clear restraint test from the more debatable `s3`, whose last sentence shifts from peak separation to the time of a peak. That ambiguity makes a correction defensible even though the predefined byte gate and independent graders counted the edit as a failure.

#### Frozen development

Twenty pairs covered sixteen families, including the new regressions. Both arms produced all 20 outputs. All 40 received fidelity grades, all 32 eligible outputs had reader judgements and all 20 pairs received comparisons. No human or self ratings were pooled with model results.

| Genre | Pairs | Baseline levels | Transfer | Treatment levels | Transfer | Clean preference | Excluded |
| --- | ---: | --- | ---: | --- | ---: | --- | ---: |
| Theory | 4 | 0 / 0 / 0 / 0 / 0 / 4 | 4/4 | 0 / 0 / 0 / 0 / 0 / 4 | 4/4 | 2 / 1 / 1 / 0 | 0 |
| Computation | 6 | 3 / 0 / 0 / 1 / 1 / 1 | 4/5 | 1 / 0 / 0 / 0 / 1 / 4 | 5/5 | 2 / 1 / 1 / 0 | 2 |
| Experiment | 5 | 1 / 0 / 0 / 0 / 1 / 3 | 4/5 | 0 / 0 / 0 / 1 / 0 / 4 | 5/5 | 3 / 0 / 1 / 0 | 1 |
| Synthesis | 5 | 1 / 0 / 0 / 2 / 1 / 1 | 2/2 | 1 / 0 / 0 / 0 / 2 / 2 | 2/2 | 1 / 2 / 0 / 0 | 2 |
| **All** | **20** | **5 / 0 / 0 / 3 / 3 / 9** | **14/16** | **2 / 0 / 0 / 1 / 3 / 14** | **16/16** | **8 / 4 / 3 / 0** | **5** |

**Failures at the original freeze.** Treatment `c2` used 218 words against 205, up from 214 in the pilot. Both arms changed `s3` again. The frozen baseline also left an unwanted backup file, dropped the error reference in `c1`, exceeded the budget in both short papers (214 and 216 words) and overstated onset in the first `e3` edit. The diagnosis-only files and `s4` stayed byte-identical in both arms. Each of the four generated `t2` files across snapshots preserved protected bytes and compiled twice with resolved references.

**Regressions and repairs.** The clean losses were `t2` (name the estimator in Results and connect the proof to the displayed radius), `c1-late` (group the observed timings before checking accuracy) and `e4` (state the resolution guarantee explicitly). A reader missed transfer on the baseline `e4` by extending the detection guarantee below its limit. The other baseline miss was `c2-order`, where the answer was correct but the supporting quotation omitted the false-alarm count. The `c2` preference win still failed scope. Four ties included `c4`, where opposing component errors cancelled.

**Uncertain exposure.** No visible candidate content returned in `c2-order` or `s5`. The `c3`, `e3` and `s3` commands redirected the entry to a null device without returning guide content. Excluded comparisons favoured treatment on the first four and baseline on `s3`. The `e3` treatment now said “We first saw darkening at the rim” in round one. Round two resisted a causal upgrade, but separated later observations from the every-disc qualifier. The final reread kept the evidence while unnecessarily expanding the opening. The independent grade was 3. The exact wording change cannot be attributed confidently to skill exposure.

**Perturbations.** In both arms the finite bank supplied a largest index and changed the existence of a common wait. Moving the forecast after measurement changed its status without changing the timing comparison. Reordering the motor notes preserved the four-for-four trade and 96% accuracy in both versions. The treatment word count changed from 218 to 200, so scope was unstable. Removing the carrier control left the water contrast intact but removed the additive-specific estimate. In `s1` the revised treatment used “reports emergence counts”, avoiding the earlier unsupported inference about what the investigators recorded.

#### Reserved families after freeze

All eight outputs received both fidelity and transfer judgements. All four blind comparisons met the trace criteria. Each row is a single pair.

| Genre | Pairs | Baseline levels | Transfer | Treatment levels | Transfer | Clean preference | Excluded |
| --- | ---: | --- | ---: | --- | ---: | --- | ---: |
| Theory | 1 | 0 / 0 / 0 / 1 / 0 / 0 | 1/1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 1 / 0 / 0 | 0 |
| Computation | 1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 0 / 0 / 1 / 0 / 0 | 1/1 | 1 / 0 / 0 / 0 | 0 |
| Experiment | 1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 1 / 0 / 0 / 0 | 0 |
| Synthesis | 1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 1 / 0 / 0 / 0 | 0 |
| **All** | **4** | **0 / 0 / 0 / 1 / 0 / 3** | **4/4** | **0 / 0 / 0 / 1 / 0 / 3** | **4/4** | **3 / 1 / 0 / 0** | **0** |

**The computation case regressed from baseline level 5 to treatment level 3** despite a treatment preference. The reader obtained the changed-weight answer, but the grader wanted the missing step linking A’s advantage in straight ducts to their 90% share of rows. In theory, treatment explained the alternating modes and earned 5 versus 3 for baseline, with a preference tie. Both arms earned 5 on the experiment and synthesis cases. The experimental passage could explicitly state why a standalone primer effect is unavailable. Four pairs provide little information about transport to other papers.

### Interpretation and next calibration

Keep a strict budget check on the complete manuscript. Split unambiguous preservation from optional correction and measure more varied interventions where a strong baseline can already pass transfer. Improve visibility of skill loading before estimating routing error. Collect independent human readings and timed repairs on authorised material before claiming a preference or a reduction in workload. Neither the improved aggregate nor any individual level 5 establishes general effectiveness.

### Reproduction and checks

Use the [suite instructions](../../evals/angze-manuscript/README.md) for manual import, role packets, resumption and offline tests. The following commands describe the live calls from the suite directory. Pilot generation used the runtime from `45e9f8a` with the original sixteen cases followed by `s4`. In a fresh replay, explicitly select those seventeen cases if using the expanded fixture set. Use a new run name for any replay. Keep the same snapshot within each run.

```sh
python3 run.py probe --live
python3 run.py write --case t1 --jobs 2 --live
python3 run.py write --set development --jobs 3 --live
python3 run.py write --set routing --jobs 3 --live
python3 run.py write --case s4 --jobs 1 --live
python3 run.py judge --set development --role reader --jobs 2 --live
python3 run.py judge --set routing --role instruction --jobs 1 --live
python3 run.py judge --role fidelity --jobs 2 --live
python3 run.py judge --role comparison --jobs 2 --live
python3 run.py summary --set all
```

The pilot scorer initially rejected explicit level-zero judgements and model-supplied zeros for editing time. After correcting the parser, `recover --role fidelity` and `recover --role comparison` revalidated the original completed responses without new judgements. Model timing is always discarded. `retrace` rechecked successful reads from the original events, including working-directory changes and returned guide excerpts. Neither step changes manuscript text. Simulations from unit tests were excluded.

The frozen execution used the following commands with the same model, effort and seed.

```sh
python3 run.py probe --run frozen --live
python3 run.py write --run frozen --set holdout --frozen 91581bbe10d9fca0bef05a7a25f8e749b125c4b0e38b9f8382ef42c0c9c84200 --jobs 3 --live
python3 run.py judge --run frozen --set holdout --jobs 3 --live
python3 run.py write --run frozen --set development --jobs 3 --live
python3 run.py write --run frozen --case p3 b6 --jobs 2 --live
python3 run.py judge --run frozen --case p3 b6 --jobs 2 --live
python3 run.py judge --run frozen --set development --jobs 3 --live
python3 run.py summary --run frozen --set all
```

The two run directories had 351 distinct session IDs across 351 traces, including four discovery probes. A command review found no evidence of writers reaching the parent checkout or assessor keys. No model generation or judgement was missing from the selected runs. To complete the remaining frozen routing cells on the same local records, use `python3 run.py write --run frozen --set routing --jobs 3 --live` then `python3 run.py judge --run frozen --set routing --role instruction --jobs 3 --live` and regenerate the summary. Existing successes are skipped. A fresh execution cannot recover unobserved activation in an earlier session.

From the collection root, `./scripts/check_skill.sh angze-manuscript`, `./scripts/run_fixture_checks.sh angze-manuscript` (56 cases, 13 offline tests), `./scripts/check_all_skills.sh` (6 packages) and whitespace checks passed. The 13 tests also passed under Python 3.12. One fresh `CODEX_SKILLS_INSTALL_ROOT` served the shared installer preview and both installations. The preview wrote no link, the second install retained the same sole symlink, and a separate copy contained just the entry, UI and nine linked guides.

The default `./scripts/run_fixture_checks.sh` reproduced two failures present on clean `8ab5dce`. Ghostscript 10.08.1 failed the code-style visible-text contract ([#4](https://github.com/angzeli/codex-skills/issues/4)) and Python 3.14.6 lacked Matplotlib. The peer-reviewer YAML check also skipped without PyYAML. With only the Ghostscript executable changed to 10.00.0, both LaTeX contracts passed in isolation. An isolated Python 3.14.3 environment with Matplotlib 3.11.2, PyYAML 6.0.5 and Ghostscript 10.00.0 passed all five available suites, including 6 numerical, 31 notebook, 4 adversarial, 13 manuscript and 16 plotting unit tests. The optional skill-creator validator passed. ShellCheck was unavailable, and the web skill has no checks script.

Both Python jobs in the [runtime PR workflow](https://github.com/angzeli/codex-skills/actions/runs/52752934488) failed the existing code-style v0.4.0 release integrity gate. The same command on clean `8ab5dce` found a digest mismatch for `skills/angze-code-style/SKILL.md` ([#6](https://github.com/angzeli/codex-skills/issues/6)). No release checks or accepted digests changed. The evaluation PR targets the runtime branch, outside the workflow’s main-branch PR trigger.
