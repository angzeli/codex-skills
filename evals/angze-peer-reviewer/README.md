# Angze Peer Reviewer evaluation material

Experimental v0.1.0. [Prompts](prompts.yaml) are **designed-not-run** positive, negative, and boundary cases. All [fixtures](fixtures/) are short invented public-safe texts, with no real bibliographic records. The [rubric](rubric.md) is for future human assessment, not a completed effectiveness evaluation.

The revision set intentionally supports a resolved causal concern, a partial variability fix, retraction of an invalid durability criticism, and a new sampling-unit inconsistency. The response letter deliberately overstates completion. These are expected outcomes for future behavioral inspection, not observed model results.

Run deterministic checks through the shared entry point:

```sh
./scripts/run_fixture_checks.sh angze-peer-reviewer
```

`checks.sh` checks canonical enum/preset data, package-local Markdown references, UI metadata, and prompt/fixture integrity. Python 3 is required. PyYAML enables full YAML parsing; if unavailable, that portion prints SKIP while dependency-free checks still run. Set `ANGZE_PEER_REVIEWER_PYTHON` to an existing interpreter with PyYAML to run that portion. No dependencies are installed and no review simulator or natural-language parser is implemented.

The checks do not test adherence to prose guardrails, trigger accuracy, scientific validity, budget obedience, or reviewer realism. A/B testing deferred. Real-manuscript calibration pending. See the [validation record](../../docs/evaluations/angze-peer-reviewer-v0.1.0.md) for actually executed checks and limitations.
