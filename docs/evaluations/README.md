# Evaluation evidence

Start with the [catalogue](../../README.md#skill-catalogue) to choose a skill or the [evaluation guide](../../evals/README.md) to run checks. A suite describes possible tests. Reports record what was actually measured for a specific runtime. A passing file check alone says little about model behaviour.

## angze-code-style

[Suite](../../evals/angze-code-style/) · [v0.4.0 evaluation](angze-code-style-v0.4.0.md) · [real notebook](angze-code-style-v0.4.0-real-notebook.md) · [manifest](angze-code-style-v0.4.0.manifest.json)

The frozen v0.4.0 notebook passed the documented preservation checks. CI pins the later unreleased runtime separately. The original acceptance does not establish equivalence for arbitrary notebooks. Earlier results belong to the predecessor at [v0.1](scientific-code-documenter-v0.1.0.md), [v0.2](scientific-code-documenter-v0.2.0.md) and [v0.3](scientific-code-documenter-v0.3.0.md).

## angze-manuscript

[English suite](../../evals/angze-manuscript/) · [benchmark protocol](../../evals/angze-manuscript/protocol.md) · [reader rubric](../../evals/angze-manuscript/rubric.md)

**v0.2.0.** The [whole-paper protocol](../../evals/angze-manuscript/v2/README.md) covers articles and three-round Letter revisions. The [sixth pilot](angze-manuscript-v0.2.0-dependencies.md) found eight ties on required repairs. A separate proof check identified an unsupported inference in a revised Letter. Check inherited proof steps independently.

Earlier studies cover the [initial pilot](angze-manuscript-v0.2.0.md), [follow-up](angze-manuscript-v0.2.0-followup.md), [quantifiers](angze-manuscript-v0.2.0-confirmation.md), [classification](angze-manuscript-v0.2.0-membership.md) and [reader evidence](angze-manuscript-v0.2.0-support.md).

**Scope.** The experimental v0.1.0 reports span several runtime and benchmark revisions. The [development](../../evals/angze-manuscript/development.json) and [holdout](../../evals/angze-manuscript/holdout.json) files at `727577e` contain 119 English writing cases. The median word budget is 115 and the maximum is 220. All six three-round revisions concern experimental science. The 40 routing prompts are separate. These studies address short passages and constrained tasks. Long-form calibration and whole-paper effectiveness remain untested.

**Writing and selection.** The [original evaluation and replay](angze-manuscript-v0.1.0.md#full-english-replay) used runtime `d3803e7` and harness `731f7b0` for the replay of 31 writing cases and 32 routing prompts. It predates the larger benchmark. See [scope and detection](angze-manuscript-v0.1.0-scope-and-detection.md), [short-outline discovery](angze-manuscript-v0.1.0-discovery.md), [editing economy](angze-manuscript-v0.1.0-economy.md) and [counts and rates](angze-manuscript-v0.1.0-rates.md).

**Timing and revision.** Follow [observation order](angze-manuscript-v0.1.0-onset.md), [first crossings](angze-manuscript-v0.1.0-bounds.md), [sampled sequences](angze-manuscript-v0.1.0-sequence.md) and [measured endpoints](angze-manuscript-v0.1.0-endpoints.md). The [final delay comparison](angze-manuscript-v0.1.0-delay.md#final-persistence-check) used runtime `6753c93` and final fixtures `baedaad`. Among pairs without another detected editor, the model judge preferred the skill on five of five repeated controls. The [four fresh pairs](angze-manuscript-v0.1.0-delay.md#fresh-evidence-on-the-final-runtime) yielded one win, two ties and one loss. The reserves are now exposed.

**Reader assessment.** [Reader transfer](angze-manuscript-v0.1.0-transfer.md) tests what a reader can infer. The [quotation study](angze-manuscript-v0.1.0-support.md#adopted-assessment) adopted `complete-span-v2` for quote support and included intermediate runtime `e9fbf8f`. Its [final check](angze-manuscript-v0.1.0-support.md#check-on-the-final-delay-runtime) reassessed six existing texts from the final delay study with fresh readers and graders. It generated no new prose or preference comparisons. Keep reader scores separate from writing outcomes.

## angze-peer-reviewer

[Suite](../../evals/angze-peer-reviewer/) · [v0.1.0](angze-peer-reviewer-v0.1.0.md) · [v0.2.0 calibration](angze-peer-reviewer-v0.2.0.md)

Deterministic checks cover configuration and links. Calibration includes limited user observations. The designed prompts do not establish A/B effectiveness, reviewer realism or editorial prediction.

## angze-plot-style

[Matplotlib suite](../../evals/angze-plot-style/) · [spectral comparison instructions](../../evals/angze-plot-style/README.md#rerun) · [resistor colour-policy comparison](../../evals/angze-plot-style/resistor_colour_eval/README.md)

Regression checks cover plotting behaviour. The comparison examples offer no general measure of visual preference. Matplotlib is required.

## angze-repo-structure

[Suite](../../evals/angze-repo-structure/) · [four-case pilot](angze-repo-structure-pilot.md) · [collection application](angze-repo-structure-collection.md)

The synthetic pilot exercised two restraint decisions, a CLI migration and an isolated export. Automatic discovery and general migration reliability remain unmeasured.

## angze-task-grader

[Suite](../../evals/angze-task-grader/) · [experimental v0.1.0rc1 decision](../../evals/angze-task-grader/reports/release_decision.md) · [smoke comparison](../../evals/angze-task-grader/reports/smoke_ab_report.md)

The decision separates original grading, rescoring and fresh execution. Synthetic grading success does not establish production time savings.

## angze-web-style

[Manual suite](../../evals/angze-web-style/) · [documentation](../../evals/angze-web-style/case-1-scientific-documentation/) · [archive](../../evals/angze-web-style/case-2-personal-archive/) · [landing page](../../evals/angze-web-style/case-3-computational-landing/)

Follow the [manual inspection guide](../../evals/angze-web-style/README.md) to compare each pair and interpret the frozen baselines. These examples have no automated checker or measured usability result.
