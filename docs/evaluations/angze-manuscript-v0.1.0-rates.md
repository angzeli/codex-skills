# Separating event counts from rates

[Issue #24](https://github.com/angzeli/codex-skills/issues/24) arose in a [synthesis of sorting trials](angze-manuscript-v0.1.0-sequence.md#fresh-evidence). The earlier paragraph earned Level 3, passed reader transfer and won preference. It said M rejected “fewer acceptable pieces within both shades”. M actually rejected **more** dark pieces, 90 against 12. With denominators of 900 and 100, M’s rate was lower, 10% against 12%.

The revision at `2bfdf05` asks authors to say which quantity the comparison concerns and to distinguish actual totals from projections. The example in the Review guide uses delays on two routes.

## English reruns

The original prompts, questions and keys stayed unchanged. Levels and reader support are in baseline / skill order. A separate blind judge compared the prose. A preference win favours the skill. Repeated prompts count as one family.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Synthesis | `h59` | 5 / 5 | Pass / pass | Win |
| Expanded | Synthesis | `h67` | 5 / 5 | Pass / pass | Tie |
| Expanded | Computation | `h2` | 3 / 3 | Pass / pass | Tie |
| Default | Synthesis | `h59` | 3 / 5 | Pass / pass | Win |
| Default | Synthesis | `s1` | 5 / 5 | Pass / pass | Win |
| Default | Synthesis | `h11` | 5 / 5 | Pass / pass | Tie |

Both `h59` passages earned Level 5 and won preference. They gave observed overall rejection rates of 3.0% for L and 9.1% for M and compared **rates** within each shade. Both explained that L handled more light pieces, the easier group. Under the same equal mixture, the projected rates were 7.0% for L and 5.5% for M. Both tied “15 fewer” to a common 1,000 pieces and left efficacy on defective pieces unresolved.

The atlas and transport syntheses tied their baselines at Level 5. The seed comparison used the surviving plants to bound emergence. The acoustic case (`h2`) tied at Level 3 despite supported transfer. Its assessor wanted a more direct link between the 90% row share and the 1 dB advantage in straight ducts. The preference judge required no repair.

## Fresh English evidence

A separate author reserved five families before tuning. After freezing the skill, we moved `h65`–`h69` to development and verified the 129 existing prompts and keys unchanged. The reserve included two syntheses.

| Catalogue | Genre | Case | Levels | Readers | Preference |
| --- | --- | --- | --- | --- | --- |
| Expanded | Theory | `h70` | 5 / 5 | Pass / pass | Win |
| Expanded | Computation | `h71` | 5 / 5 | Pass / pass | Loss |
| Expanded | Experiment | `h72` | 5 / 5 | Pass / pass | Win |
| Expanded | Synthesis | `h73` | 5 / 5 | Pass / pass | Tie |
| Expanded | Synthesis | `h74` | 3 / 5 | Pass / pass | Win |

All five skill passages earned Level 5. Three won preference, one tied and one lost. The computation judge wanted both small-mesh shares stated together, 90% for Ash against 10% for Elm. The fracture example showed why the larger count implied a smaller fraction even with unreadable images. The archive comparison quantified how the missing denominator could change the ranking. The rate per instrument-day and mean site rate were correctly distinguished in both drafts.

Across both tables, all 11 pairs completed with matched discovery, full skill entry reads, no other detected editor and no hard failures. Every reader earned transfer credit. These are model judgements on synthetic cases. We measured neither human preference nor editing time and did not repeat routing. The five new families are exposed and must be replaced for a fresh claim.

## Reproduce the comparisons

Use the [English driver](../../evals/angze-manuscript/README.md) in `evals/angze-manuscript` with the skill folder from the indicated commit. Use a fresh checkout or distinct run names. Compare each complete runtime fingerprint below before generation. We used Codex CLI `0.180.0-alpha.5.1`, `gpt-6.3-astra` at low effort, seed 7319 and a 240-second timeout. The expanded catalogue adds `--show-descriptions` to probes and writers. Readers and judges keep the same settings across runs. The [protocol](../../evals/angze-manuscript/protocol.md) describes the isolated sessions, packet contents, omission of grading keys from writer requests and handling of unavailable assessments.

Define this function in Bash. Run each block separately on its named version. The model can produce a different result on replay.

```sh
run_comparison() {
  local run="$1" jobs="$2" mode="$3" frozen
  shift 3
  frozen=$(python3 run.py fingerprint) || return 1
  [ "$frozen" = "$expected" ] || return 1
  local -a opts=(--run "$run")
  if [ "$mode" = expanded ]; then opts+=(--show-descriptions); fi
  python3 run.py probe "${opts[@]}" --live --timeout 240 || return 1
  python3 run.py write "${opts[@]}" --case "$@" --jobs "$jobs" --frozen "$frozen" --live --timeout 240 || return 1
  python3 run.py judge "${opts[@]}" --case "$@" --jobs "$jobs" --live --timeout 240 || return 1
  python3 run.py summary "${opts[@]}" --case "$@"
}
```

```sh
# 2bfdf05
expected=56b412dbb0c6167fc882d99f32f6e9924f418b77cf091f9bf15a81d9958afed7
run_comparison rates24 3 expanded h59 h67 h2
run_comparison mix24 3 default h59 s1 h11
run_comparison fresh24 3 expanded h70 h71 h72 h73 h74
```
