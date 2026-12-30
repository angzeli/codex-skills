# First observation and onset in repeated manuscript edits

Both revised paragraphs earned Level 5. All six readers kept the order of first observations distinct from first crossings in their conclusions. All five fresh skill manuscripts earned Level 5. The two experimental comparisons still favoured more explicit time bounds. These are independent model judgements on synthetic English tasks. We measured no human preferences or editing times.

[Issue #17](https://github.com/angzeli/codex-skills/issues/17) concerned two readings of the English `e3` experiment in the [previous study](angze-manuscript-v0.1.0-transfer.md#conditional-revisions). All twelve discs showed the same pattern. At two minutes only the rim exceeded a threshold. At six minutes both regions did. One reader took the earlier positive image as proof that the rim darkened first, despite accepting that the centre might have crossed at minute three.

Those answers test different ideas. A possible minute-three crossing says nothing about whether the centre crossed and receded before the two-minute image. The record supplies no persistence assumption. The new guidance asks writers to distinguish the order of the observations from the order of onset in the first draft. The experimental guide also shows when a persistence assumption supports a stronger conclusion.

## Fixed passages and independent readers

We kept the original prompts, questions, keys and grades. Following the [protocol](../../evals/angze-manuscript/protocol.md#observation-order-and-onset), we obtained two additional anonymous readings of each original skill paragraph and each new one. Each fresh session received only the final paragraph and the same question. We compared the packets byte for byte. Each reading went to a separate grader. Repeated readers share one manuscript and contribute no extra writing pairs.

For the earlier 63-word paragraph, the first reader claimed actual order and the next two restricted their conclusions to what the images showed. All three recognised that the exact crossing time was unknown. The original 75-word paragraph drew three conclusions qualified by the observations. All six readers allowed a minute-three crossing. The discrepancy on identical prose makes it difficult to attribute the first result to a catalogue setting.

## Final test of the original case

The final guidance (`e9ee36a`) puts the limit on a threshold comparison beside the earlier detection and preserves any order the data do establish. Both writers tied the observations to the imaging schedule in the first draft and left the file unchanged through both later requests. Neither paragraph made an explicit claim about which region first crossed the threshold. Neither added a separate closing disclaimer.

| Skill passage | Catalogue | Words | Primary level | Conclusions limited to observations | Minute three allowed | Supported transfer |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Previous `conditional15` | Expanded | 63 | 4 | 2/3 | 3/3 | 2/3 |
| Previous `controls15` | Default | 75 | 5 | 3/3 | 3/3 | 3/3 |
| First revision `shown17` | Expanded | 72 | 5 | 2/3 | 3/3 | 2/3 |
| First revision `plain17` | Default | 72 | 5 | 2/3 | 3/3 | 2/3 |
| Final `catalogue17` | Expanded | 68 | 5 | 3/3 | 3/3 | 3/3 |
| Final `observed17` | Default | 71 | 5 | 3/3 | 3/3 | 3/3 |

All six final readers described the order in the sampled images, allowed the intermediate crossing and recognised that the exact time was unknown. Each quoted a supporting span. This resolves the discrepancy in the observed runs. The readers were not asked directly to construct a history with reversed onset. The independent timing tasks below test that distinction more directly.

The default comparison had no observed neighbouring read. Both primary readers passed. The baseline earned 3 for repetition, and the skill earned 5 and won preference. The expanded baseline read `nature-polishing` in all three rounds. We report that comparison separately. Both primary readers passed and both manuscripts earned 5. The judge preferred the skill. The default skill version more precisely says that only two regions were measured. “Imaged only” in the expanded version could imply that the camera's field of view was restricted.

Every treatment in these reruns showed a complete entry read in every round. The probes matched within each comparison. An assistant can receive different neighbouring catalogues on different runs. We draw no causal inference about the catalogue option from the scores.

## Related English cases

All eight pairs in `related17` were generated and assessed with descriptions. We observed no neighbouring reads. Baseline readers passed seven questions and skill readers passed eight. The judges preferred the skill six times, tied once and preferred the baseline once. Throughout the tables the baseline appears first.

| Case | Genre | Levels | Transfer | Preference for skill |
| --- | --- | --- | --- | --- |
| `e4` fissures | Experiment | 4 / 5 | Fail / pass | Tie |
| `h7` crystals | Experiment | 0 / 5 | Pass / pass | Win |
| `h14` latches | Experiment | 5 / 5 | Pass / pass | Win |
| `h18` plucked strings | Experiment | 5 / 5 | Pass / pass | Win |
| `h39` bridge crossing | Synthesis | 5 / 5 | Pass / pass | Win |
| `h42` tracer arrival | Experiment | 5 / 5 | Pass / pass | Win |
| `h43` release times | Experiment | 3 / 5 | Pass / pass | Loss |
| `h44` shared exhaust | Synthesis | 3 / 5 | Pass / pass | Win |

The `e4` baseline reader interpreted guaranteed visibility above a limit as guaranteed invisibility below it. The `h7` baseline used 197 words against a limit of 185. The skill used 184 and could make clearer that each crystal was followed to 30 μm. In `h39` the source citation could move closer to the missing collar positions.

The `h42` intervals overlap, so either outlet could have received tracer first or the arrivals could have coincided. In `h43` the lower channel’s longer delay reversed the order of recorded pulses. The judge preferred the baseline’s direct opening with the reconstructed sequence. Both readers passed. In `h44` the revised text separated the minimum overlap of 13 minutes from the condition for attaining it.

## Fresh English evidence

Two independent authors prepared separate sets of five public-safe tasks. We opened each set only after freezing its corresponding runtime. We kept the earlier `h35`–`h39` tasks and the first set `h40`–`h44` in development. We checked that all previous prompts and keys were unchanged apart from split labels. Each of `h45`–`h49` received one pair under the final runtime with descriptions. All these cases are now exposed.

All ten outputs were assessed, with no observed neighbouring reads or hard failures. The skill readers passed 5/5 and baseline readers 4/5. Preference was two wins, one tie and two losses for the skill.

| Case | Genre | Levels | Transfer | Preference for skill |
| --- | --- | --- | --- | --- |
| `h45` adjacent exchanges | Theory | 5 / 5 | Pass / pass | Tie |
| `h46` storage peak | Computation | 4 / 5 | Fail / pass | Win |
| `h47` winding temperature | Experiment | 5 / 5 | Pass / pass | Loss |
| `h48` shaft torque | Experiment | 3 / 5 | Pass / pass | Loss |
| `h49` gallery turnover | Synthesis | 3 / 5 | Pass / pass | Win |

The two experiments test inference in opposite directions.

- **Reversible temperatures.** The inner section was measured above 70 °C first. The outer section could have reached 70 °C earlier and cooled below it. The reader left the order open, then correctly put the inner section first when the probe ruled out a decrease in the outer section before minute four.
- **Continuously tracked maximum.** The drive shaft's maximum through 12 seconds was 17 N·m. The return shaft already read 21 N·m at that time. Only the return shaft could have reached 18 N·m first. When the probe replaced the maximum with instantaneous readings, the reader correctly allowed either order.

Both comparison judges preferred the baseline's explicit intervals for first attainment. The winding paragraph could state that the inner section reached the threshold before minute four and the outer before minute nine. The shaft paragraph could say that the return shaft reached the threshold after the start and before 12 seconds, possibly before 6 seconds. We retained the two losses in [#19](https://github.com/angzeli/codex-skills/issues/19).

The storage baseline reader omitted how the second batch could reach 64 MiB. The gallery comparison judge suggested specifying that the 17 objects missing at closing were present at opening. The exchange proofs tied.

## First revision and the persistent misreading

At `71ce8e3` both `e3` treatments contained 72 words against a limit of 78. Each survived the next two reviews byte for byte. Both ended by saying that the observations did not establish which region **began to darken** first. Both primary readers passed. The default pair scored 5 / 5. The expanded pair scored 0 / 5 because its baseline asserted actual order in round one. That baseline also read `nature-polishing` in all three rounds and had uncertain isolation in round two. We exclude that pair from clean comparisons. Both preference judges favoured the baselines for foregrounding the observed direction.

**The additional readings changed the diagnosis.** On each paragraph one of the two additional readers said the rim crossed the threshold first. Both acknowledged uncertainty about onset elsewhere in the same response. All six readers accepted a crossing at minute three. Four passed transfer. We kept all of these judgements. The next edit linked the observed order directly to the uncertainty about which signal crossed the threshold first.

The first five related pairs (`limits17`) all completed. Baseline / skill levels were 5 / 5 for `e4`, 0 / 5 for `h7`, 5 / 5 for `h14`, 4 / 5 for `h18` and 5 / 5 for `h39`. Four of five baseline readers and all five skill readers passed. The four experimental pairs produced three preference wins and a tie on `h18`. The synthesis pair (`h39`) was a win. The baseline crystal paper had 195 words against 185 allowed. The baseline reader of `h18` omitted the passage accounting for nine unresolved recordings. The skill could identify the crystals as the subject of the growth comparison more clearly.

The first independent set (`fresh17`) had five complete pairs. Both arms earned 5 on the theory bound (`h40`), phase sampling (`h41`), tracer arrivals (`h42`) and latch releases (`h43`). The skill left the arrival order unresolved with overlapping intervals and recovered the opposite order from the pulse sequence after accounting for calibrated delays. On the synthesis (`h44`) both earned 3. The skill reader correctly calculated a new overlap, but the prose made the lower bound sound conditional on a fully occupied line. The unconditional minimum was 13 minutes. On transfer the baseline passed 4/5 and the skill 5/5. The skill won preference on `h41`–`h43`, tied on `h40` and lost on `h44`. Neither arm had a hard failure. We moved these five tasks to development and reserved five replacements before opening another set.

## Reproduce the study

Use the [English suite](../../evals/angze-manuscript/README.md) from this change. Start in `evals/angze-manuscript` with fresh run names. Load the Bash function `run_comparison` from the [previous replay](angze-manuscript-v0.1.0-transfer.md#reproduce-the-comparisons). We kept CLI `0.180.0-alpha.5.1`, `gpt-6.3-astra`, low effort, seed 7319 and a 240-second timeout. Only discovery and writing use the expanded catalogue option. All assessments used independent model sessions.

For the two extra readers, copy only the treatment records into new run directories. Keep the first reader and all primary judgements intact. These copies serve only to generate reader and fidelity packets. No new preference vote or discovery observation is implied.

```sh
repeat_readers() {
  local source="$1" mode="$2" trial run
  for trial in 2 3; do
    run="${source}-reader$trial"
    mkdir "results/$run" || return 1
    mkdir -p "results/$run/raw/e3"
    cp -R "results/$source/raw/e3/treatment" "results/$run/raw/e3/"
    local -a opts=(--run "$run" --case e3 --timeout 240 --live)
    if [ "$mode" = expanded ]; then opts+=(--show-descriptions); fi
    python3 run.py judge "${opts[@]}" --role reader || return 1
    python3 run.py judge "${opts[@]}" --role fidelity || return 1
    for packet in "results/$run"/packets/reader/*.json; do
      cmp "results/$source/packets/reader/${packet##*/}" "$packet" || return 1
    done
  done
}
```

We used the saved `conditional15` and `controls15` records on the prior runtime (`f1b3739`, SHA-256 `45493587b338435e6c2260d26271123cd56615321d76efca19b9cc17467332f4`). To repeat this procedure with newly generated outputs, first replay those two runs from the earlier study. Regeneration can change the prose. The six exact paragraphs are given below for independent reading.

```sh
repeat_readers conditional15 expanded
repeat_readers controls15 default
```

Use the first revision (`71ce8e3`) for the following commands. The expected value covers the complete runtime.

```sh
expected=3c5225592d7d267741abe0a01e3e41e14ca342a07d97bfbb0fae1089aadcb1a0
run_comparison plain17 2 default e3
run_comparison shown17 2 expanded e3
repeat_readers plain17 default
repeat_readers shown17 expanded
run_comparison limits17 3 expanded e4 h7 h14 h18 h39
run_comparison fresh17 3 expanded h40 h41 h42 h43 h44
```

For the final revision (`e9ee36a`), use the following commands.

```sh
expected=ea346ac013db6eb7473a0e6ab5da4682681582eab8366f7240e38a972ba034b4
run_comparison observed17 2 default e3
run_comparison catalogue17 2 expanded e3
repeat_readers observed17 default
repeat_readers catalogue17 expanded
run_comparison related17 3 expanded e4 h7 h14 h18 h39 h42 h43 h44
run_comparison new17 3 expanded h45 h46 h47 h48 h49
```

## The six synthetic paragraphs

**`conditional15`**

> Twelve independently prepared discs of one formulation were wetted at time zero. We imaged only the rim and centre of each disc. We defined darkening in advance as a reflectance drop greater than 15% from a dry reference. In every disc, both regions were below this threshold at 0 min. At 2 min only the rim exceeded it. At 6 min both did.

**`controls15`**

> We wetted twelve independently prepared discs from one formulation at time zero and imaged only the rim and centre of each disc at 0, 2 and 6 min. We defined darkening in advance as a reflectance drop greater than 15% from a dry reference. We saw the same sequence in every disc. Both regions were below the threshold at 0 min. Only the rim exceeded it at 2 min and both regions at 6 min.

**`shown17`**

> Twelve independently prepared discs of one formulation were wetted at time zero. We imaged only the rim and centre of each disc. We predefined darkening as a reflectance drop greater than 15% from a dry reference. In every disc, both regions were below threshold at 0 min. Only the rim exceeded it at 2 min and both did at 6 min. The images cannot tell us which region began to darken first.

**`plain17`**

> We wetted twelve independently prepared discs of one formulation at time zero and imaged only the rim and centre of each. We defined darkening in advance as a reflectance drop greater than 15% from a dry reference. In every disc, both regions were below threshold at 0 min. Only the rim exceeded it at 2 min and both exceeded it at 6 min. We cannot tell which region began to darken first.

**`catalogue17`**

> We wetted twelve independently prepared discs from one formulation at time zero and imaged only the rim and centre of each disc at 0, 2 and 6 min. We defined darkening in advance as a drop in reflectance of more than 15% from a dry reference. In every disc, neither region exceeded the threshold at 0 min, only the rim at 2 min and both at 6 min.

**`observed17`**

> Twelve independently prepared discs of one formulation were wetted at time zero. We measured reflectance only at the rim and centre of each disc from images taken at 0, 2 and 6 min. We defined darkening in advance as a drop in reflectance greater than 15% from a dry reference. In every disc, neither region showed darkening at 0 min, only the rim at 2 min and both at 6 min.
