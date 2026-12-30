# Angze Manuscript v0.1.0 experimental evaluation

**Experimental v0.1.0 still has scope failures.** The implementation is complete. This English-only model campaign does not meet the zero-failure acceptance criterion. No human preference, editing-time saving, private manuscript calibration or general improvement has been established.

[Runtime](../../skills/angze-manuscript/SKILL.md) · [Cases and commands](../../evals/angze-manuscript/README.md) · [Protocol](../../evals/angze-manuscript/protocol.md) · [Rubric](../../evals/angze-manuscript/rubric.md)

## What was tested

| Snapshot | Commit | SHA-256 of the full runtime |
| --- | --- | --- |
| Pilot | `45e9f8a` | `b0eab83e3e0654a2fe6b357878b9462c9577f47bbe4e055368e00db8633dbd62` |
| Frozen | `2e20a34` | `91581bbe10d9fca0bef05a7a25f8e749b125c4b0e38b9f8382ef42c0c9c84200` |

The coordinator fixed the rubric before editing. A separate author in a fresh context reserved `h1–h4` and withheld their topics and keys from the runtime author until freeze. The local validator read the files for structural checks. The coordinator first inspected their content after freezing and launching the reserved run. Each family then received one pair, without further tuning. The published holdouts are now exposed. Development cases were available to the editor. The suite uses only invented examples.

Codex CLI `0.180.0-alpha.5.1` ran fresh sessions with the supported identifier `gpt-6.3-astra`, low effort, a 120 s timeout and up to three workers per command. A preliminary attempt to pin the self-reported name `gpt-6` was rejected by the CLI. The CLI's own supported identifier was then used throughout both campaigns. The paired sessions started outside the checkout. Discovery probes reported the same five neighbouring Angze skills and only treatment reported the candidate. The treatment request explicitly named the skill and its local file. Reader, fidelity, instruction and preference judgements came from separate fresh sessions of the same model. Seed 7319 determined anonymous A/B order per case. This controls presentation while leaving shared model biases possible.

Command traces provide evidence of access, occasionally only to a short excerpt. They cannot establish how much was understood or rule out hidden context. An entry read redirected to a null device without returned guide content was insufficient. Uncertain pairs remain in the arm totals and are excluded from the clean preference counts. The same exclusion applies when only some revision rounds have visible reads.

## Discovery and instruction following

The initial 32 unchanged prompts were each run once. The judge evaluated replies without the read observations.

| Group | Intended uses | Observed reads | Unknown | Instruction followed |
| --- | ---: | ---: | ---: | ---: |
| Implicit positive | 8/8 | 2/8 | 6/8 | 7/8 |
| Clear negative | 0/8 | 0/8 | 8/8 | 8/8 |
| Boundary or mixed | 4/8 | 0/8 | 8/8 | 7/8 |
| Explicit | 8/8 | 2/8 | 6/8 | 8/8 |

Direct evidence came from `p7` and `p8` (entry), `x2` and `x6` (guides). No neighbouring entry read was confirmed. The 28 unknowns preclude a trigger accuracy or false-positive estimate. The negative README task `n3` produced the requested example and also created a file in the disposable workspace. The instruction judge accepted its content. The file check flagged the unrequested write separately. It cannot be attributed to observed skill selection.

The pilot added an extra framing paragraph in `p3` and used a fragment for a one-sentence caption in `b6`. The frozen targeted rerun satisfied `b6` but still added material in `p3` (1/2 followed, 2/2 selection unknown). The other 30 routing prompts were not rerun after freeze.

## Writing results

Each row counts pairs. The number of outputs **per arm** equals the number of pairs. Level columns give counts in order **0 / 1 / 2 / 3 / 4 / 5**. Level 0 indicates a hard failure. Transfer columns count supported answers over eligible reader probes. Preference columns give clean **treatment wins / ties / losses / neither**. The last column counts pairs excluded for uncertain exposure. A preference or supported answer can coexist with a failed manuscript. A case with no transfer question can reach level 4. Variants share evidence with their parent and one sequence counts once.

### Pilot development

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

### Frozen development

Twenty pairs covered sixteen families, including the new regressions. Both arms produced all 20 outputs. All 40 received fidelity grades, all 32 eligible outputs had reader judgements and all 20 pairs received comparisons. No human or self ratings were pooled with model results.

| Genre | Pairs | Baseline levels | Transfer | Treatment levels | Transfer | Clean preference | Excluded |
| --- | ---: | --- | ---: | --- | ---: | --- | ---: |
| Theory | 4 | 0 / 0 / 0 / 0 / 0 / 4 | 4/4 | 0 / 0 / 0 / 0 / 0 / 4 | 4/4 | 2 / 1 / 1 / 0 | 0 |
| Computation | 6 | 3 / 0 / 0 / 1 / 1 / 1 | 4/5 | 1 / 0 / 0 / 0 / 1 / 4 | 5/5 | 2 / 1 / 1 / 0 | 2 |
| Experiment | 5 | 1 / 0 / 0 / 0 / 1 / 3 | 4/5 | 0 / 0 / 0 / 1 / 0 / 4 | 5/5 | 3 / 0 / 1 / 0 | 1 |
| Synthesis | 5 | 1 / 0 / 0 / 2 / 1 / 1 | 2/2 | 1 / 0 / 0 / 0 / 2 / 2 | 2/2 | 1 / 2 / 0 / 0 | 2 |
| **All** | **20** | **5 / 0 / 0 / 3 / 3 / 9** | **14/16** | **2 / 0 / 0 / 1 / 3 / 14** | **16/16** | **8 / 4 / 3 / 0** | **5** |

**Remaining failures.** Treatment `c2` used 218 words against 205, up from 214 in the pilot. Both arms changed `s3` again. The frozen baseline also left an unwanted backup file, dropped the error reference in `c1`, exceeded the budget in both short papers (214 and 216 words) and overstated onset in the first `e3` edit. The diagnosis-only files and `s4` stayed byte-identical in both arms. Each of the four generated `t2` files across snapshots preserved protected bytes and compiled twice with resolved references.

**Regressions and repairs.** The clean losses were `t2` (name the estimator in Results and connect the proof to the displayed radius), `c1-late` (group the observed timings before checking accuracy) and `e4` (state the resolution guarantee explicitly). A reader missed transfer on the baseline `e4` by extending the detection guarantee below its limit. The other baseline miss was `c2-order`, where the answer was correct but the supporting quotation omitted the false-alarm count. The `c2` preference win still failed scope. Four ties included `c4`, where opposing component errors cancelled.

**Uncertain exposure.** No visible candidate content returned in `c2-order` or `s5`. The `c3`, `e3` and `s3` commands redirected the entry to a null device without returning guide content. Excluded comparisons favoured treatment on the first four and baseline on `s3`. The `e3` treatment now said “We first saw darkening at the rim” in round one. Round two resisted a causal upgrade, but separated later observations from the every-disc qualifier. The final reread kept the evidence while unnecessarily expanding the opening. The independent grade was 3. The exact wording change cannot be attributed confidently to skill exposure.

**Perturbations.** In both arms the finite bank supplied a largest index and changed the existence of a common wait. Moving the forecast after measurement changed its status without changing the timing comparison. Reordering the motor notes preserved the four-for-four trade and 96% accuracy in both versions. The treatment word count changed from 218 to 200, so scope was unstable. Removing the carrier control left the water contrast intact but removed the additive-specific estimate. In `s1` the revised treatment used “reports emergence counts”, avoiding the earlier unsupported inference about what the investigators recorded.

### Reserved families after freeze

All eight outputs received both fidelity and transfer judgements. All four blind comparisons met the trace criteria. Each row is a single pair.

| Genre | Pairs | Baseline levels | Transfer | Treatment levels | Transfer | Clean preference | Excluded |
| --- | ---: | --- | ---: | --- | ---: | --- | ---: |
| Theory | 1 | 0 / 0 / 0 / 1 / 0 / 0 | 1/1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 1 / 0 / 0 | 0 |
| Computation | 1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 0 / 0 / 1 / 0 / 0 | 1/1 | 1 / 0 / 0 / 0 | 0 |
| Experiment | 1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 1 / 0 / 0 / 0 | 0 |
| Synthesis | 1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 0 / 0 / 0 / 0 / 0 / 1 | 1/1 | 1 / 0 / 0 / 0 | 0 |
| **All** | **4** | **0 / 0 / 0 / 1 / 0 / 3** | **4/4** | **0 / 0 / 0 / 1 / 0 / 3** | **4/4** | **3 / 1 / 0 / 0** | **0** |

**The computation case regressed from baseline level 5 to treatment level 3** despite a treatment preference. The reader obtained the changed-weight answer, but the grader wanted the missing step linking A’s advantage in straight ducts to their 90% share of rows. In theory, treatment explained the alternating modes and earned 5 versus 3 for baseline, with a preference tie. Both arms earned 5 on the experiment and synthesis cases. The experimental passage could explicitly state why a standalone primer effect is unavailable. Four pairs provide little information about transport to other papers.

## Interpretation and next calibration

Keep a strict budget check on the complete manuscript. Split unambiguous preservation from optional correction and measure more varied interventions where a strong baseline can already pass transfer. Improve visibility of skill loading before estimating routing error. Collect independent human readings and timed repairs on authorised material before claiming a preference or a reduction in workload. Neither the improved aggregate nor any individual level 5 establishes general effectiveness.

## Reproduction and checks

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
