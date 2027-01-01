# Changelog

All notable changes to this collection are documented here. No remote release has been published.

## Unreleased

### Added

- Experimental `angze-manuscript` v0.2.0 and an [opt-in English evaluation](evals/angze-manuscript/v2/README.md) with sixteen original manuscript projects. The [pilot](docs/evaluations/angze-manuscript-v0.2.0.md) recorded one win, one loss and six ties against v0.1.0. Retain v0.1.0 while fidelity issues remain.
- English manuscript [evaluation suite](evals/angze-manuscript/) with 40 discovery prompts, 119 writing cases, blinded reader and comparison packets, manual imports and offline CI checks.
- Experimental `angze-manuscript` v0.1.0 with nine guides for drafting and revising scientific arguments, figures, proofs and supplementary material.
- Experimental `angze-peer-reviewer` v0.1.0 instruction-first package with five independent settings, six overridable presets, review/revision-audit/panel modes, grounded fairness checks, stable issue tracking, and budget-aware report templates.
- Public-safe peer-review fixtures, designed but unexecuted behavioral prompts, a future human-review rubric, and deterministic configuration/metadata/reference checks through the existing fixture entry point.
- Experimental `angze-task-grader` v0.1.0rc1 runtime with T0-T4 execution contracts, validation floors and ceilings, scientific-computing overrides, scope-expansion gates, controlled JSON evaluation mode, and an explicit composition boundary for artifact/domain skills.
- Synthetic grading, routing, implementation, and one dual-skill composition case; eight public-safe fixture repositories; and a standard-library evaluation harness.
- Deterministic task-grader fixture validation in repository CI.

### Changed

- Adopted `angze-manuscript` v0.2.0 for local use by author choice.

- Revised proof and comparison guidance in experimental `angze-manuscript` v0.2.0. The [sixth pilot](docs/evaluations/angze-manuscript-v0.2.0-dependencies.md) recorded eight ties on required repairs. An inherited proof gap recurred in an exposed Letter. Retain v0.1.0.
- Kept decision rules beside worked comparisons and corrected the isolation check for verified returns from manuscript guides. The [fifth pilot](docs/evaluations/angze-manuscript-v0.2.0-support.md) found one repair win for v0.2.0 and seven ties. Only synthesis improved on required repairs. Continue calibration with v0.1.0 in use.
- Preserved overlapping classifications and optimality conditions during manuscript revisions. The [fourth pilot](docs/evaluations/angze-manuscript-v0.2.0-membership.md) recorded two wins, five ties and one exclusion for experimental v0.2.0. Both wins came in experimental research. Continue calibration with v0.1.0 in use.
- Distinguished optimal choices from universal guarantees and kept quantitative evidence with each inference in experimental `angze-manuscript` v0.2.0. The [third pilot](docs/evaluations/angze-manuscript-v0.2.0-confirmation.md) recorded seven ties and one loss on eight new projects. Retain v0.1.0.
- Revised proof checks, preservation of measured effects, cumulative duration and table summaries in the experimental manuscript skill. The [eight-project follow-up](docs/evaluations/angze-manuscript-v0.2.0-followup.md) recorded two wins, one loss, four ties and one exclusion. Retain v0.1.0 after a new first-round proof error.
- Clarified which premises a reader quotation must support and separated assessment versions. See the [English evaluation](docs/evaluations/angze-manuscript-v0.1.0-support.md).
- Preserved delay explanations when tightening reviewer edits. See the [English evaluation](docs/evaluations/angze-manuscript-v0.1.0-delay.md).
- Clarified counts and rates for unequal groups and distinguished observed totals from common-mixture projections. See the [English evaluation](docs/evaluations/angze-manuscript-v0.1.0-rates.md).
- Updated `angze-manuscript` to pair time bounds with the measurements that establish them. The [English endpoint study](docs/evaluations/angze-manuscript-v0.1.0-endpoints.md) tests whether readers can use those measurements under a changed condition.
- Revised `angze-manuscript` to preserve an author’s observed finding and the scope of a repeated sequence through reviewer edits. The [English reruns](docs/evaluations/angze-manuscript-v0.1.0-sequence.md) track all three rounds and reader support separately.
- Updated `angze-manuscript` to give first-crossing bounds for each signal and account for the full paper when working to a word limit. The [English comparisons](docs/evaluations/angze-manuscript-v0.1.0-bounds.md) separate reader answers from editorial preference.
- Revised `angze-manuscript` to distinguish first detection from onset when reporting sampled changes. The [English timing study](docs/evaluations/angze-manuscript-v0.1.0-onset.md) compares independent readings of the same passages and tests new evidence.
- Updated `angze-manuscript` to explain how a derived measure is calculated and when the evidence supports combining its inputs. The [English reader study](docs/evaluations/angze-manuscript-v0.1.0-transfer.md) checks whether a reader can apply the explanation to new observations.
- Revised `angze-manuscript` to combine a detection guarantee with the observation, remove repeated findings during substantive edits and preserve quantities and their scope when reserving space for later revisions. The [English study](docs/evaluations/angze-manuscript-v0.1.0-economy.md) includes three new three-round edits.
- Clarified short manuscript planning requests in the skill catalogue. The [English discovery comparison](docs/evaluations/angze-manuscript-v0.1.0-discovery.md) tests the default CLI and an opt-in catalogue with descriptions against the same prompts.
- Updated `angze-manuscript` to keep comparisons inside requested outlines, preserve separately requested prose and explain what a negative observation can exclude. See the [English evaluation](docs/evaluations/angze-manuscript-v0.1.0-scope-and-detection.md).
- Revised `angze-manuscript` to budget the whole paper, preserve sound prose during conditional edits and explain why a change of weights reverses a ranking. Explicit writing comparisons now require a trace showing the complete skill entry.
- Calibrated `angze-peer-reviewer` to experimental v0.2.0 while preserving all five settings, presets, and modes: recommendations follow supported findings, issues remain independently trackable, Review-framework criticisms require specific grounding, verification disclosure stays proportional, and prior-review-blinded reassessment is an optional protocol. Separated potential impact from confidence and made reviewer likelihood informative-only.
- Defined independent authority for task-grader engineering effort and `angze-code-style` artifact preservation; stricter safety, preservation, and editability constraints win without translating or comparing numeric tiers.
- Limited overrides to the four declared categories and require them only when they materially alter the primary tier's normal execution contract.
- Tightened contract checks for allowed overrides, non-empty fields, actionable stop conditions, T3/T4 hard triggers, and proportional T0/T1 validation ceilings.
- Treat the scoped-edit and repeat-validation changes in `angze-code-style` at `8ab5dce` as unreleased. CI checks the active runtime separately from the v0.4.0 files and manifest at `a2ef1ef`. The v0.4.0 notebook acceptance applies only to the frozen release.

### Validated

- Replayed the [complete English manuscript suite](docs/evaluations/angze-manuscript-v0.1.0.md#full-english-replay). The skill had zero hard writing failures in 19 CLI pairs and 12 separately assessed manual pairs. One routing reply exceeded scope and one transfer answer overstated a detection limit.
- In the [manuscript follow-up](docs/evaluations/angze-manuscript-v0.1.0.md#follow-up), the revised skill passed both previous scope failures and recovered Level 5 on the weighting case. Five of seven fresh pairs completed with no treatment hard failures. The CLI blocked the other two treatments.
- Ran the [angze-manuscript v0.1.0 pilot](docs/evaluations/angze-manuscript-v0.1.0.md) and a frozen evaluation. The frozen treatment failed scope in 2/20 development cases. All four reserved pairs passed fidelity in both arms. Model judgements provide no human preference estimate.
- Historical original 25-case execution: 21/25 under the earlier override expectations.
- Retrospective rescore of those exact preserved contracts: 25/25 under corrected override semantics; this was not a new execution.
- Fresh final-runtime full execution: 25/25, with no hard-trigger undergrade and no evaluation-mode worktree mutation.
- Final dual-skill composition case: 1/1, with the generated notebook byte-identical, no tracked edit, an explicit preservation constraint, and no numeric-tier comparison.
- Full implicit-routing execution: 8/8 positive and 8/8 negative outcomes by observed task-grader `SKILL.md` reads, with no observed false positive or false negative.
- Existing six-case synthetic behavioral A/B plus focused iterations remains valid, with no observed correctness regression or speculative dependency/abstraction.

### Known limitations

- Peer-review A/B testing remains deferred. User-reported real-manuscript calibration is limited; v0.2.0 does not validate reviewer realism, editorial prediction, or comprehensive scientific validity. Nine new synthetic behavioral cases are designed, not executed; see [the calibration record](docs/evaluations/angze-peer-reviewer-v0.2.0.md). The [v0.1.0 validation record](docs/evaluations/angze-peer-reviewer-v0.1.0.md) is retained unchanged.
- Synthetic evidence supports correctness and scope restraint but does not establish stable wall-time, command-count, or token savings.
- Routing evidence measures skill-file reads in the current Codex JSON event stream, not general production routing performance.
- The full routing execution spans a preserved five-prompt segment and an eleven-prompt resumed segment because the app was interrupted between prompts; every counted prompt has a completed raw event trace.
- The default Python lacks PyYAML for the optional skill-creator validator; repository-owned structural and deterministic validation passed.

## [0.4.0] - 2026-08-28

### Added

- Scientific and artifact contract inventory with `evidence-backed`, `observable-only`, and `unknown` classifications.
- Tier 0–3 risk grading and standardized review findings.
- First-class conservative Jupyter Notebook policy, role classification, and progressive references.
- Dependency-free notebook structural/locality validator, deterministic synthetic probe, four notebook fixtures, and hard-gate tests.
- Comment-pruning rules that consolidate real data contracts instead of adding narration or erasing useful context.
- Fresh-pass idempotence checks and dirty-target preservation.

### Changed

- Renamed the active skill from `scientific-code-documenter` to `angze-code-style` as a clean break; the old invocation is not retained as an alias.
- Runtime behavior now covers scientific contracts, notebook artifacts, pruning, and explicit preservation boundaries.
- Controlled A/B evaluation now includes notebooks plus Python, Shell, LaTeX, and HTML regressions.
- Historical v0.1–v0.3 results remain predecessor evidence rather than acceptance of the changed runtime.

### Validated

- Six editing fixtures averaged 17.5/18, with six skill wins and behavior preservation at 3/3 throughout.
- Editable, review-only, pruning, and generated notebook hard gates, including exact probe output and byte-level locality.
- Six accepted editing candidates remained byte-identical on fresh second passes.
- Positive implicit triggering at 10/10 and false triggering at 1/10.
- Full post-rename trigger rerun at 10/10 positives and 0/10 negatives, plus one renamed editable-notebook validation and byte-identical fresh second pass.
- Authorized immutable real tutorial-notebook acceptance: zero-edit review, controlled Markdown-only A/B, strict notebook validation, unchanged executable sources, and byte-identical fresh-session idempotence.

### Known limitations

- One notebook feature-development prompt falsely triggered the skill in the original matrix; the post-rename rerun did not reproduce it.
- Manual A/B scoring was not independently blind.
- ShellCheck and rendered LaTeX compilation were unavailable in the original local acceptance environment. Deterministic Shell contracts and static LaTeX contracts passed. ShellCheck subsequently ran and passed under the existing policy in remote CI on Ubuntu for Python 3.11 and 3.12; rendered LaTeX compilation remains a disclosed, non-blocking confidence-depth limitation.
- Deterministic fixtures and bounded Markdown-only real-notebook evidence do not prove general notebook equivalence or scientific correctness.
- Human scientific review remains required; the release remains experimental.

## [0.3.0] - 2026-07-29

### Added

- Real-repository ORCA Shell acceptance evidence.
- Multi-script Shell inventory and contract validation.
- Mock and dry-run preservation checks.
- Command, restart, failure, cleanup, and generated-input comparisons.

### Validated

- Production-style ORCA Shell scripts and review-only repository inspection.
- CLI, environment, exit-code, trap, cleanup, ordering, input-generation, and output-contract preservation.

### Known limitations

- No expensive production calculation was launched.
- Cluster-specific behavior remains outside the current acceptance scope.
- Human scientific review remains required.

## [0.2.0] - 2026-07-28

### Added

- Adversarial synthetic Shell, LaTeX, and HTML evaluation fixtures.
- Deterministic contracts for exit codes, manifests, rendering, labels, DOM behavior, CSV bytes, ordering, scaling, accessibility, and byte-fragile generated outputs.
- Language-specific explicit, implicit, negative, review-only, and generated-file trigger coverage.

### Changed

- Expanded tested language coverage and release evidence without changing the accepted v0.1.0 runtime instructions.

### Validated

- Shell aggregate-failure behavior, ORCA input preservation, manifest contracts, strict-mode restraint, and review-only behavior.
- LaTeX labels, macros, scientific values, conditional compilation, normalized rendered content, and fragile-template preservation.
- HTML DOM and accessibility contracts, CSV export, data ordering, display scaling, formatting, and generated-snapshot preservation.
- Cross-language trigger discovery, false-trigger, review-only, and generated-file boundaries.

### Known limitations

- Non-Python real-repository validation remains outstanding.
- Human review remains required before scientific documentation changes are merged.

## [0.1.0] - 2026-07-28

### Added

- Experimental `scientific-code-documenter` skill.
- Scientific documentation hierarchy and language-specific readability rules.
- Evidence-grounded guidance for units, shapes, conventions, and numerical context.
- Reusable validation, fixture-checking, discovery, and installation tooling.
- Controlled evaluation fixtures, prompt matrix, adversarial cases, and scoring rubric.

### Fixed

- Prevented unsupported inference of units, physical roles, correction meanings, and conversion semantics.
- Enforced review-only mode when a stale comment is identified instead of applying an unrequested edit.

### Validated

- Full five-fixture controlled A/B suite.
- Explicit and positive implicit trigger behavior.
- Negative false-trigger behavior.
- Review-only and explanation-only boundary scope adherence.
- Real-repository acceptance on a scientific Python XPS fitting workbench.

### Known limitations

- This first release remains experimental.
- The strongest real-repository evidence currently comes from Python; other supported languages have fixture-level coverage.
- Human scientific review remains required before merging generated documentation changes.
