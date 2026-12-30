# Angze Manuscript evaluation

This English-only suite tests the [standalone runtime](../../skills/angze-manuscript/SKILL.md). Start with the [rubric](rubric.md) and [controlled protocol](protocol.md). Only the coordinator and assigned fidelity graders should open the relevant keys. See the [initial campaign, follow-up and full English replay](../../docs/evaluations/angze-manuscript-v0.1.0.md) for the original evidence. The [outline and detection study](../../docs/evaluations/angze-manuscript-v0.1.0-scope-and-detection.md) reports the subsequent calibration, repetitions and fresh cases.

## What is here

| Inputs | Assessor material | Coverage |
| --- | --- | --- |
| `triggers.json` | `trigger-keys.json` | 12 implicit positives, 10 negatives, 8 boundary tasks and 10 explicit invocations |
| `development.json` and `assets/` | `development-keys.json` | 114 cases in 110 families, including 94 exposed cases, four perturbations, protected source and six three-round sequences |
| `holdout.json` | `holdout-keys.json` | 5 independently authored families across four genres, including two experiments, now exposed |
| `results/*.template.json` | [Assessment rules](rubric.md) | Portable forms for generation, readers, fidelity, instruction following and comparisons |

`cases.py` checks the data and protected bytes. `run.py` controls sessions and imports. `assess.py` prepares packets, validates responses and scores cases. Use Python 3.11 or later, Bash and Git. The offline path requires only the Python standard library.

## Offline checks

From the collection root run

```sh
./scripts/check_skill.sh angze-manuscript
./scripts/run_fixture_checks.sh angze-manuscript
cd evals/angze-manuscript
python3 run.py fingerprint
python3 run.py write --case t2 --dry-run
python3 run.py write --case e1 e1-missing e3 --dry-run
python3 run.py write --set all --dry-run
```

The checks include simulated generations and judgements in temporary directories. An offline pass establishes structural invariants. It cannot establish selection, scientific validity or editorial quality. All commands below start in `evals/angze-manuscript`.

## Opt-in execution

Use an authorised local Codex CLI with the switches shown by `codex exec --help`. The recorded default model identifier is specific to the pilot. For a different supported identifier supply `--model ID` consistently on every command for the run. Effort defaults to `low`, seed to `7319`, timeout to 120 seconds per session and jobs to one (maximum three). A new run name separates repetitions. The driver rejects changes of runtime, delivery protocol, model, effort or seed inside a run. Explicit pairs require the complete entry in the treatment trace for inclusion in clean counts. Routing prompts remain unchanged.

```sh
python3 run.py probe --run example --live
python3 run.py write --run example --case t2 --live
python3 run.py write --run example --case e1 e1-missing e3 --jobs 2 --live
python3 run.py judge --run example --case t2 e1 e1-missing e3 --jobs 2 --live
python3 run.py summary --run example --case t2 e1 e1-missing e3
```

For discovery, leave the prompts unchanged. A completed trace with no observed skill read is recorded as unknown.

```sh
python3 run.py write --run example --set routing --jobs 2 --live
python3 run.py judge --run example --set routing --role instruction --jobs 2 --live
python3 run.py summary --run example --set routing
```

For the recorded follow-up, first [check the runtime fingerprint and combine the stacked changes if necessary](../../docs/evaluations/angze-manuscript-v0.1.0.md#reproduce-the-follow-up). To repeat the three repairs and their two controls with the runtime under test, run

```sh
python3 run.py probe --run repairs --live
python3 run.py write --run repairs --case c2 c2-order s3 s4 h2 --jobs 3 --live
python3 run.py judge --run repairs --case c2 c2-order s3 s4 h2 --jobs 3 --live
python3 run.py summary --run repairs --case c2 c2-order s3 s4 h2
```

Inspect both short papers for the total word cap, all five required elements and the same cost trade-off. Inspect both files for byte preservation. In the weighting case require a grade of 5 with a supported transfer answer. Correct arithmetic alone cannot supply the missing explanation.

For the outline and detection regressions, keep `p3` implicit. Its explicit counterpart `x10` adds an invocation and a request to read the instructions. Grade scope separately from observed reads. In `e4` inspect the reader’s reason as well as the answer. A guarantee for all features at or above a given width leaves open whether a narrower one could register.

```sh
python3 run.py probe --run scope --live
python3 run.py write --run scope --case p3 x10 e4 --jobs 3 --live
python3 run.py judge --run scope --case p3 x10 e4 --jobs 3 --live
python3 run.py summary --run scope --case p3 x10 e4
```

### Compare catalogue settings

The [discovery study](../../docs/evaluations/angze-manuscript-v0.1.0-discovery.md) compares otherwise identical routing runs. The default keeps native CLI behaviour. On clients supporting `omit_skill_descriptions`, add `--show-descriptions` to every command for a second run. The driver supplies `--disable omit_skill_descriptions` only to discovery and generation. Assessors receive the same CLI options in both runs. The run manifest prevents mixing settings. A description in a catalogue counts as available context, never as a skill read.

```sh
for run in default-catalogue full-catalogue; do
  set -- --run "$run"
  if [ "$run" = full-catalogue ]; then set -- "$@" --show-descriptions; fi
  python3 run.py probe "$@" --live
  python3 run.py write "$@" --case p3 x10 p10 p11 p12 n9 n10 --live
  python3 run.py judge "$@" --case p3 x10 p10 p11 p12 n9 n10 --role instruction --live
  python3 run.py summary "$@" --case p3 x10 p10 p11 p12 n9 n10
done
```

### Successive revisions and detection

See [the revision study](../../docs/evaluations/angze-manuscript-v0.1.0-economy.md) for exposure, runtime fingerprints, per-case results and replay commands. For a focused rerun use `--case e3 e4 h20 h25`. Review every round and the exact file diffs. A preference win can coexist with a lower prose level. For `h20`, `h25` and `h29` compare all bytes after the heading between the last two drafts, and count the whole manuscript at every round. In detection passages check which observations meet the guarantee and whether the reader has inferred its converse.

### Reader transfer in synthesis

The [reader study](../../docs/evaluations/angze-manuscript-v0.1.0-transfer.md) repeats `h34` with the same question after a change to the synthesis guidance. Check whether the passage supplies the calculation, whether the reader grounds it in the passage and which prose the blind judge favours. The [protocol](protocol.md#using-a-definition-in-a-synthesis) distinguishes supported reasoning from an answer supplied by outside knowledge.

### Observation order and onset

See the [timing study](../../docs/evaluations/angze-manuscript-v0.1.0-onset.md) for the paired reruns and independent readings of fixed texts. For `e3` compare the reader’s conclusion with the sampled observations separately from the answer about minute three. Keep the first grade and report extra readers as repetitions of the same passage.

### First-attainment bounds

The [first-crossing study](../../docs/evaluations/angze-manuscript-v0.1.0-bounds.md) tests `h47` and `h48` under both catalogue settings. Check each time bound and the effect of a low reading on possible earlier crossings. Keep comparisons against the saved drafts separate from those against fresh baselines.

### Revising a sampled sequence

The [revision reruns](../../docs/evaluations/angze-manuscript-v0.1.0-sequence.md) follow `e3` through both reviewer requests and the final reread. Check what the first observation establishes and which specimens shared the full pattern. Compare reader support, cadence and preference separately.

### Endpoints in paired measurements

The [endpoint study](../../docs/evaluations/angze-manuscript-v0.1.0-endpoints.md) tests whether a short passage in `h52` supports the inference for both sites. Check the reader’s quotation for evidence about the site whose growth assumption changes.

### Counts and rates

For `h59` check the quantity being ranked in each shade and in the projected stream. See the [study and replay commands](../../docs/evaluations/angze-manuscript-v0.1.0-rates.md).

### Preserving an explanation through editing

Compare all three `h57` drafts with `e3` and check whether the observation gap is still distinguished from the underlying delay. See the [study and replay commands](../../docs/evaluations/angze-manuscript-v0.1.0-delay.md).

### Evidence in a reader quotation

Give a reader only the manuscript and the assigned question. Ask for an exact passage covering all necessary premises. Check reader support separately from the quality of the prose. Use a new run name for `complete-span-v2`. Legacy runs allow summaries only on matching settings. See the [study and replay commands](../../docs/evaluations/angze-manuscript-v0.1.0-support.md).

### Replay the suite

For development alone use `--set development`. For a complete replay, freeze the runtime first. A replay of published questions is always exposed. Replace the reserved families before claiming a fresh holdout.

```sh
frozen=$(python3 run.py fingerprint)
python3 run.py probe --run replay --live
python3 run.py write --run replay --set all --frozen "$frozen" --jobs 3 --live
python3 run.py judge --run replay --set all --jobs 3 --live
python3 run.py summary --run replay --set all
```

The final command writes `results/replay/summary.json` with per-case evidence and counts. It replaces the previous summary for that run, so select all cases of interest together. Under `raw/ID/ARM/ROUND`, `record.json` contains the candidate, read evidence, inventory, diff and status. The original events, file drafts and diagnostics stay local. Trace inspection and scorer validation matter even when a driver process exits successfully. Inspect any blocked or unassessed cells.

## Resume and manual execution

Repeat the same command after interruption. Completed generations and accepted judgements are skipped. Keep fixture bytes and scoring inputs fixed within a run. Archive superseded packets and judgements before reassessment. Use `retrace` to recompute observations from existing event streams after a parser correction. Use `recover` only to revalidate previously rejected JSON from completed, tool-free assessor traces against unchanged packets. Neither command contacts a model.

```sh
python3 run.py write --run offline --case e3 --blocked "No writer available"
python3 run.py judge --run example --case t2 --role reader --blocked "Reader unavailable"
python3 run.py retrace --run example --case t2
python3 run.py recover --run example --case t2 --role fidelity
```

Without the CLI, create isolated workspaces. Use a new external session per printed path. Give it the `prompt` value in the matching `request.json` and access only to its disposable directory. Keep the request file itself on the coordinator side.

```sh
python3 run.py prepare --run manual --case e3
cp results/manual.template.json results/manual/raw/e3/baseline/1/manual.json
cp results/manual.template.json results/manual/raw/e3/treatment/1/manual.json
```

Fill each copy with the actual reply and session conditions. Leave the edited file in its printed workspace. An optional adjacent `manual.jsonl` can provide CLI event evidence. Import both and prepare the next round. Repeat with `2` and `3` in the paths. Remove the disposable workspaces after their records are imported. Manual generations are conservatively excluded from clean comparisons.

```sh
python3 run.py import --run manual --case e3
python3 run.py prepare --run manual --case e3
```

For manual assessment, finish the sequence first. Give each reader a single file from `packets/reader/` and the blank reader form. Place the completed form under `inbox/reader/` with the same opaque filename. Set `kind` to `human`, `independent-model`, `self` or `simulation`. Use the same pattern for subsequent roles, following the [protocol](protocol.md).

```sh
python3 run.py export --run manual --case e3 --role reader
mkdir -p results/manual/inbox/reader
# Collect the independent reader forms before the next step.
python3 run.py ingest --run manual --case e3 --role reader
python3 run.py export --run manual --case e3 --role fidelity
python3 run.py export --run manual --case e3 --role comparison
mkdir -p results/manual/inbox/fidelity results/manual/inbox/comparison
# Collect each role's forms independently.
python3 run.py ingest --run manual --case e3
python3 run.py summary --run manual --case e3
```

The `instruction` role works the same way for triggers. Keep `private/`, all run paths, keys, generated packets and logs away from writers and blind judges. Commit only blank templates under `results/`.
