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

The following commands continue from the evaluation directory. Model sessions require the authorised CLI with ephemeral execution, JSON events and the specified model available. Keep the default context. A missing completion or unusable assessment is unavailable. Do not trim a manuscript to fit. Validation of development sources runs once per content identity. Reserved projects require independent validation outside the editor context before admission. All six reserved cohorts are now exposed. Reusing these projects is a replay.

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

## Second reserved cohort

The [follow-up design](followup.md) keeps the original scoring and protects the second set of eight projects with a separate seal. The original reserve uses suffix 2, the follow-up suffix 3. A seal for one cannot admit the other. Never pool the two. From the evaluation directory, with the B export above, use an unused run name for a new sample.

```bash
F=$(python3 v2/study.py freeze --set followup --confirm-freeze)
python3 v2/study.py plan --set followup --freeze "$F"
python3 v2/study.py run --set followup --freeze "$F" --run cohort3 --jobs 4 --live
python3 v2/study.py summary --set followup --freeze "$F" --run cohort3
```

For an exposed cs2 regression alone, freeze the original reserve with the current controller and use `--ids cs2` instead of `--set followup`. Keep every round. The short requests are `python3 v2/continuity.py remainder C example --case h5 h69 h51` and `python3 v2/continuity.py panel C example --case h25 h10 t2 h20 h29 h57 h79 c2 c2-order`. Substitute B for C to compare the predecessor. Add `--live` only for intentional new generations.

To recompute an older local run, use its pinned runtime and controller. For example, from the repository root with the original private results retained, this reproduces the first pilot offline. The archive is disposable. No current package is replaced.

```bash
set -e
here=evals/angze-manuscript
old=$(mktemp -d)
git archive dec8317 skills/angze-manuscript "$here" | tar -xf - -C "$old"
ln -s "$PWD/$here/results/v2" "$old/$here/results/v2"
(cd "$old/$here" && python3 v2/study.py summary --set reserve --freeze e78f0526e7e628f9f0db847f7a4d3e65a7b35cbdc1a58d5ce3d73edc671ba6a8 --run reserved)
```

## Third independent cohort

The [quantifier and transfer registration](confirmation.md) adds suffix 4 with its own seal. Use the historical export above. From the evaluation directory these are the selections used for the primary short comparisons, the scheduled C repeats, the exposed Letter and the eight fresh projects. Use new run names for new samples. This cohort is now exposed. Selection by explicit ID also requires the corresponding cohort seal.

```bash
for arm in B C
do
  python3 v2/continuity.py remainder "$arm" trial --case h69 h51 h5 --jobs 3 --live
  python3 v2/continuity.py panel "$arm" trial --case h10 t2 h79 h25 h20 h29 t1 t1-finite --jobs 3 --live
done
python3 v2/continuity.py remainder C trialrepeat --case h69 --live
python3 v2/continuity.py panel C trialrepeat --case h10 t2 h79 --jobs 3 --live
python3 v2/fixed.py results/v2/continuity/trial/panel/C --panel h10 t2 h79 --live
E=$(python3 v2/study.py freeze --set followup --confirm-freeze)
python3 v2/study.py run --ids ts3 --freeze "$E" --run trial --live
F=$(python3 v2/study.py freeze --set confirmation --confirm-freeze)
python3 v2/study.py plan --set confirmation --freeze "$F"
python3 v2/study.py run --set confirmation --freeze "$F" --run trial4 --jobs 4 --live
python3 v2/study.py summary --set confirmation --freeze "$F" --run trial4
```

For fixed.py, use the saved continuity arm directory and match its track with `--panel` or `--remainder`. It repeats the anonymous reader twice on the identical final text, reassesses each answer and requests an independent premise audit. It needs the saved reader and fidelity packets for every selected ID. Omit `--live` to check selection and packet agreement offline. For example, `python3 v2/fixed.py results/v2/continuity/trial/remainder/C --remainder h69` checks a saved duration packet. The original three historical questions remain the default.

## Fourth independent cohort

The [membership registration](membership.md) keeps the short selections above. From the evaluation directory with the historical export, use separate run names and seals for each long-form group. The suffix 4 and ts3 replays are exposed. Suffix 5 was held back until evaluation and is now exposed too. Never pool the groups or reuse a previous run name with new inputs.

```bash
E=$(python3 v2/study.py freeze --set followup --confirm-freeze)
python3 v2/study.py run --ids ts3 --freeze "$E" --run theorycheck --live
R=$(python3 v2/study.py freeze --set confirmation --confirm-freeze)
python3 v2/study.py run --ids rs4 cs4 cd4 rd4 --freeze "$R" --run classification --jobs 4 --live
F=$(python3 v2/study.py freeze --set membership --confirm-freeze)
python3 v2/study.py plan --set membership --freeze "$F"
python3 v2/study.py run --set membership --freeze "$F" --run trial5 --jobs 4 --live
python3 v2/study.py summary --set membership --freeze "$F" --run trial5
```

## Fifth independent cohort

The [support registration](support.md) distinguishes the exposed replays from eight previously sealed English projects. Suffix 6 is now exposed. Use the evaluation directory and the frozen B export as above. Set a new prefix for each new sample and keep it for resumption. Repeating a live command with the unchanged manifest resumes missing work. Replace `run` with `summary` and drop `--jobs 4 --live` for offline long-form replay.

```bash
tag=trial6
for arm in B C
do
  python3 v2/continuity.py remainder "$arm" "$tag" --case h69 h5 h51 --jobs 3 --live
  python3 v2/continuity.py panel "$arm" "$tag" --case t1-finite t1 h10 t2 h79 h25 --jobs 3 --live
done
python3 v2/continuity.py remainder C "${tag}repeat" --case h69 --jobs 3 --live
python3 v2/continuity.py panel C "${tag}repeat" --case t1-finite --jobs 3 --live
python3 v2/fixed.py "results/v2/continuity/$tag/panel/C" --panel t1-finite --live
python3 v2/fixed.py "results/v2/continuity/$tag/remainder/C" --remainder h69 --live
E=$(python3 v2/study.py freeze --set confirmation --confirm-freeze)
python3 v2/study.py run --ids cd4 rd4 rs4 --freeze "$E" --run "${tag}exposed" --jobs 4 --live
I=$(python3 v2/study.py freeze --set membership --confirm-freeze)
python3 v2/study.py run --ids cs5 --freeze "$I" --run "${tag}isolation" --jobs 4 --live
F=$(python3 v2/study.py freeze --set support --confirm-freeze)
python3 v2/study.py plan --set support --freeze "$F" --run "$tag"
python3 v2/study.py run --set support --freeze "$F" --run "$tag" --jobs 4 --live
python3 v2/study.py summary --set support --freeze "$F" --run "$tag"
python3 v2/metrics.py "results/v2/papers/$tag"/summary-*.json
```

The final command expects one saved summary. If an interrupted run also produced a partial summary, specify the completed filename. Use the original controller and runtime for historical evidence. The directory check now recognises an exact four-level return from the assigned references directory when the successful command shows matching text from each named guide. It checks the rest of that command separately. Historical exclusions stand.

## Sixth independent cohort

See the [registration and exposure sequence](dependencies.md). The suffix 7 packets are now exposed. The first three snapshots predate the final runtime and registration addenda. Use the controller files from this study with the matching runtime and registration for those historical runs. Do not overwrite saved results. Commands start in the evaluation directory with the B export in place. For a new sample choose unused names. Resume with unchanged names and seals. The short checks were last run before the final Review guide edit. A fixed reading requires an actual saved manuscript. Skip it for missing generations, including h69 on the third snapshot. The first three long-form passes used `--ids rd4 cd4 rs4` with the confirmation seal and `--ids ts3` with a separate followup seal as well as `--ids ts6` with the support seal.

```bash
for arm in B C
do
  python3 v2/continuity.py remainder "$arm" trial7 --case h69 h5 h51 --jobs 3 --live
  python3 v2/continuity.py panel "$arm" trial7 --case t1-finite t1 h10 t2 h79 h25 --jobs 3 --live
done
python3 v2/fixed.py results/v2/continuity/trial7/remainder/C --remainder h69 --live
python3 v2/fixed.py results/v2/continuity/trial7/panel/C --panel t2 --live
R=$(python3 v2/study.py freeze --set confirmation --confirm-freeze)
T=$(python3 v2/study.py freeze --set support --confirm-freeze)
python3 v2/study.py run --ids rd4 rs4 --freeze "$R" --run decisions4 --jobs 4 --live
python3 v2/study.py run --ids ts6 --freeze "$T" --run exhaustive4 --jobs 4 --live
F=$(python3 v2/study.py freeze --set dependencies --confirm-freeze)
python3 v2/study.py plan --set dependencies --freeze "$F" --run trial7
python3 v2/study.py run --set dependencies --freeze "$F" --run trial7 --jobs 4 --live
python3 v2/study.py summary --set dependencies --freeze "$F" --run trial7
python3 v2/metrics.py results/v2/papers/trial7/summary-*.json
```

For the additional independent readings of the two exposed C manuscripts, use the same saved projects and original source reviews. This replay is separate from the primary summaries. The following runs offline on the final recorded directories. To generate new readings, change the two input run names and output directory together, then use `--live` instead of `--summary`. Run from the evaluation directory.

```bash
(
cd v2
python3 - --summary <<'PY'
from study import *
from types import SimpleNamespace
import sys

assert sys.argv[1:]==['--live'] or sys.argv[1:]==['--summary']
live=sys.argv[1]=='--live'
def repeat(item):
    run_id,i,depth=item
    src=STUDY/run_id
    manifest=load(src/'manifest.json')
    config=settings()
    require(config==manifest['config'],'changed settings')
    verify_reserve([i],manifest['freeze'],config)
    p=Project.read(i)
    require(p.fingerprint==manifest['projects'][i],'wrong project')
    article=src/'runs'/i/'C'
    records=[load(article/str(j+1)/'submitted.json')['record'] for j in range(len(p.data['rounds']))]
    review=load(article/'review/accepted.json')['result']
    require(all(r['exposure']['clean'] for r in records),'exposure')
    level=0 if any(r['hard'] for r in records+review['rounds']) else review['level']
    docs=records[-1]['files']
    folder=BASE/'dependencies/repeats4'/i/depth
    immutable(folder/'manifest.json',dict(run=run_id,config=config,freeze=manifest['freeze'],
                                        draft=identity(docs),level=level,depth=depth))
    ctx=SimpleNamespace(config=config,action='assess' if live else 'summary',live=live,timeout=900)
    result=reading(ctx,folder,p,docs,depth,level)
    if result:
        immutable(folder/'result.json',result)
    print(i,depth,result and result['level'],flush=True)
with ThreadPoolExecutor(4) as pool:
    list(pool.map(repeat,[(tag,i,k) for tag,i in [('decisions4','rd4'),('exhaustive4','ts6')]
                          for k in ('main','full')]))
PY
)
```
