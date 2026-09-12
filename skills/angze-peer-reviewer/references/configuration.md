# Configuration and independent limits

Read [configuration.json](configuration.json) as the authoritative enums, defaults, and preset values. It is data for instruction interpretation, not an executable parser. All presets are overridable; modes are separate from presets and lenses.

## Resolve the effective configuration

Subject to higher-priority instructions, resolve each field in this order:

1. Explicit user prohibitions and hard constraints.
2. Explicit individual settings.
3. Selected preset.
4. Available previous effective configuration in revision-audit.
5. Conservative manuscript-type fallback.
6. Global defaults.

Hard constraints are persistent restrictions, not replaceable preset values. In an audit, retain recorded hard constraints unless the user clearly revises them; distinguish inherited constraints from current ones. A clear later correction wins within one level. If ambiguity remains, use narrower action permission and disclose the interpretation in the header. Never silently expand scope, budget, or execution authority.

Interpret `preset-or-severity | manuscript_type | scope` positionally. A first token matching a preset applies that preset; otherwise a valid severity changes only severity. Blank/omitted positions use the resolution order above. `preset: mild` applies the whole preset; `severity: mild` changes only severity and never resets other explicit settings. Natural-language "Reviewer 2 mode" selects the `reviewer-2` preset unless a separate mode is specified. Mild/harsh reviewer aliases select their corresponding presets. Unsupported or ambiguous values must be disclosed, not presented as new enums; use a conservative recognized setting when possible.

Accept manuscript/sections, SI, previous review/version, response letter, target journal, and output path as task inputs; do not turn these into extra configuration dimensions.

For `auto`, classify the actual readable content: synthesis of studies as review, a defended viewpoint as perspective, original results as original-research, planned work as proposal. For hybrids, choose an operational classification, state why, and identify any separate original component. Genre fallback does not secretly change severity, scope, or budget. If readable content is too limited to classify, state a provisional classification or leave auto unresolved and bound the review accordingly.

## Scope: what may be diagnosed

| Scope | Permitted scrutiny |
| --- | --- |
| argument-only | Claims, definitions, logic, structure, internal consistency, wording strength, and how supplied evidence is described. Identify correlation-to-causation leaps, but do not perform a full design, raw-data, or statistical audit. |
| evidence-aware | Also claim–evidence alignment, literature comparisons, mechanisms, counterexamples, confounding, and source support. Assess available evidence gaps without an unlimited methods audit. |
| full-scientific | Also experimental/computational design, controls, statistics, reproducibility, measurement limits, alternative mechanisms, and data sufficiency, only for accessible material. Missing raw-data access is not defective raw data. |

## Budget: what revisions may be recommended

| Budget | Permitted recommendations |
| --- | --- |
| text-only | Reword, narrow or delete claims, reorganize existing text/citations/information, clarify definitions and qualifications. Do not request new searches, analyses, figures, or primary research. |
| literature+analysis | Also literature additions, comparison tables, conceptual figures, and reasonable secondary analysis of existing accessible data. No new wet-lab work, characterization, or primary computation. |
| new-work-allowed | Also new controls, characterization, experiments, or computations, when scope, genre, and hard constraints permit. Apply the new-work necessity and discrimination rules below. |

New DFT, MD, quantum-chemistry calculations, or other new research results are primary work even when cheap or quick. Recomputing a statistic from already supplied data can be secondary analysis. Budget limits recommended revisions; it does not alone prohibit targeted reviewer verification under applicable tool/user rules or authorize any execution.

For each proposed new-work item, label necessity `essential`, `strongly recommended`, `optional`, or `likely reviewer overreach`. State the two explanations it discriminates, what different outcomes would mean, why existing evidence is insufficient, a cheaper alternative if available, and what would remain unproven. Instrument lists without scientific justification are not revision advice. Overreach belongs in rebuttal preparation, never mandatory priorities.

## Constraint examples

- `reviewer-2` + no new experiments: retain full-scientific scope; cap budget at literature+analysis unless other new primary research is explicitly allowed. Do not smuggle in new computations.
- No wet-lab work + explicit permission to recommend a particular new calculation: preserve that granular exception; other forbidden work stays forbidden. Recommendation permission still is not execution permission.
- `full-scientific` + `text-only` is valid: diagnose within scope, propose text options, and identify what remains unresolved.
- `argument-only` + `new-work-allowed` is valid: budget does not expand the diagnostic scope or justify out-of-scope research demands.
- Changing severity alone does not change finding validity, diagnostic scope, or revision permissions.
