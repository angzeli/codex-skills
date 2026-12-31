# Whole-paper trial, version 2.0

This opt-in track leaves the original CLI and its exact single-span scoring intact. Read the [design](design.md), [decision inventory](inventory.md) and [assessment protocol](protocol.md). Start at the repository root in Bash with Python 3.11 or newer. Only commands containing `--live` contact the configured Codex runner. Use original synthetic packets only. A reader repeat is a new sample of a fixed text. A new run can produce different manuscripts.

## Historical controls

Export the exact trees once into the ignored results directory. The commands require local history through the ablation commit. Do not overlay an existing tree.

```bash
set -eu -o pipefail
E=evals/angze-manuscript
R="$E/results/v2"
mkdir -p "$R"
mkdir "$R/base" "$R/ablation"
git archive e85e0d934dce42394096a65310539c878440d98b skills/angze-manuscript | tar -x -C "$R/base"
git archive 7416c74 skills/angze-manuscript | tar -x -C "$R/ablation" --strip-components=1
chmod -R a-w "$R/base" "$R/ablation"
cd "$E"
python3 run.py check
python3 run.py fingerprint
python3 v2/test_bundle.py -q
python3 v2/continuity.py route B demo --case x1
python3 v2/continuity.py route C demo --case x1 --live
python3 v2/continuity.py panel B short --case h52 s3 --live
python3 v2/continuity.py panel C short --case h52 s3 --live
python3 v2/continuity.py remainder B extended --live
python3 v2/continuity.py remainder C extended --live
python3 v2/continuity.py diagnostic D prune --live
python3 v2/continuity.py diagnostic B prior --live
python3 v2/continuity.py diagnostic C candidate --live
```

Omit `--case` on route and panel to run all 40 routing prompts or the registered 37 English cases. The remainder adds the 82 other historical text cases. Keep separate names for distinct plans or snapshots. Routing invokes the original prompts as supplied. The writing adapter always uses the legacy treatment instruction for the selected runtime. It imports the historical packet builder, forms, judgement validator and cumulative scoring. The standard legacy paired driver remains the route for ordinary Codex versus one skill on the original cases. For fixed reader repeats only, `python3 v2/fixed.py /path/to/original/results --live` requires the original ignored final27 and quote27 run directories. Do not reconstruct missing original packets.

## Projects and blinding

A project directory contains the ordered contract in project.json, shuffled records in source.md, starting files in initial/ and the private assessment map in key.json. Draft files can start empty. A revision has three instructions. Each arm carries forward its own submitted bytes. A variant replaces exactly one source segment and supplies an amendment to the original evidence map for the assessor. Count whole components by whitespace, including markup. The order in the contract defines the view. Main includes integral captions. Full includes support and protected files. Every link triple names the source, required literal and target. The controller checks anchor presence, inventory, protected bytes and marker edges. Assessors check whether the actual target warrants the reference, even if two labels are syntactically valid.

The following commands continue from the evaluation directory. Model sessions require the authorised CLI with ephemeral execution, JSON events and the specified model available. Keep the default context. A missing completion or unusable assessment is unavailable. Do not trim a manuscript to fit. Validation of development sources runs once per content identity. Reserved projects require independent validation outside the editor context before admission. Both splits in this release have already been authored. Running published material again is a replay.

```bash
python3 v2/validate_sources.py td1 ts1 cd1 cs1 ed1 es1 rd1 rs1 --live
python3 v2/study.py plan --ids td1
python3 v2/study.py run --set controls --run controls --live
python3 v2/study.py run --ids td1 --run pilot --live
python3 v2/study.py run --ids ts1 cd1 cs1 ed1 es1 rd1 rs1 --run development --jobs 3 --live
python3 v2/study.py run --ids td1 cd1 ed1 rd1 --variant --run changes --jobs 2 --live
python3 v2/study.py write --ids es1 --run edits --live
python3 v2/study.py assess --ids es1 --run edits --live
python3 v2/study.py summary --ids es1 --run edits
F=$(python3 v2/study.py freeze --confirm-freeze)
python3 v2/study.py plan --ids td2 --freeze "$F"
python3 v2/study.py run --set reserve --freeze "$F" --run reserved --jobs 4 --live
python3 v2/study.py summary --set reserve --freeze "$F" --run reserved
```

Use the last command's filename with `python3 v2/metrics.py results/v2/papers/reserved/summary-DIGEST.json`. For matched short outputs supply the B summary as the first argument and the C summary with `--compare`. Names and hashes live under results/v2. Keep private mappings, source-aware packets, tool logs, manuscript drafts, answer keys and any manual responses away from writers and readers. Runtime discovery probes are a check, never proof of total isolation. Successful traces distinguish entry and guide reads from a listing. Unobserved selection stays unknown.

## Recovery and manual handling

Repeat the same invocation and run name to resume under the unchanged manifest. Keep every earlier attempt. The controller skips accepted judgements and immutable submissions, including null or incomplete outcomes. Inspect failed attempts before using the remaining retry. A changed runtime, harness, seed, source or plan requires a new directory. Recompute paper outcomes without model calls via `summary`. For the legacy adapter replace `--live` with `--summary`. Keep all summary versions. A new random draw is never recovery.

For manual sessions use a distinct run. From the same directory run `python3 v2/study.py prepare --ids ts1 --run hand`. Give a fresh writer only its request and temporary workspace. Next to each manual-request.json save manual.json with nonempty response and conditions strings. Run `python3 v2/study.py import --ids ts1 --run hand`. Repeat prepare/import until all three rounds are available. For sequential role packets use `python3 v2/study.py export --ids ts1 --run hand`, provide only packet.json and form.json with the appropriate role instruction in judges.py, then place the completed form as manual.json beside the packet. Run `python3 v2/study.py ingest --ids ts1 --run hand` and repeat for newly unlocked roles. Keep the mapping file private. Do not mix manual observations with the automated endpoint. The optional [human form](human.md) records actual editorial work separately.
