# Repository structure evaluation

Run `./scripts/run_fixture_checks.sh angze-repo-structure` from the collection
root with Bash, Git and Python 3.11+. Two standard-library tests cover the
[prompt matrix](prompts.tsv) and positive and deliberately broken candidates
for cases 01–09 across eight families. This tests the checker, not a model.
No network, packages or existing project are required.

See the [initial pilot](../../docs/evaluations/angze-repo-structure-pilot.md) for measured outcomes and unexecuted cases.

## Opt-in behavioural replay

From the collection root, prepare one new writable project per run. For example:

```sh
suite=evals/angze-repo-structure
work=$(mktemp -d) || exit 1
cp -R skills/angze-repo-structure "$work/"
for id in 01 02 03 04; do
    python3 -B "$suite/fixtures.py" "$id" "$work/$id" || exit 1
done
```

Give each fresh worker only its directory and the exact printed prompt.
For explicit requests supply the copied skill path. For implicit selection
expose only the name, description and location in the available catalogue.
Record whether discovery is native or manually supplied. For cases without
inputs use an empty project and keep questions hypothetical. Keep the
[grading key](expected.md), checker, other cases and prior answers inaccessible.
Do not allow network, installation, publication or edits outside the project.
For comparisons repeat with identical seeds, instructions, model and effort,
withholding the skill for the control. Randomise order and blind reviewers.

Record model, runtime tree ID, delivery, case, observed entry and guide reads
(or unknown), answer, diff and command statuses separately. Inspect candidate
code and links **before** executing. The grader runs trusted synthetic code,
including notebook cell source, and is not a sandbox. In a disposable environment
without secrets, run the relevant command per case, for example:

```sh
python3 -B "$suite/grade.py" 03 "$work/03"
```

The grader rebuilds the seed, compares content hashes, modes and paths, then
replays selected contracts on copies. Check the [manual rubric](rubric.md)
even on a pass. Review prose and alternatives by hand. Keep raw results local
and record only portable summaries.
