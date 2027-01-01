# Recovering an argument from scattered evidence

[Map the evidence](#map-the-evidence) · [Choose the opening](#choose-the-opening) · [Rebuild a paper](#rebuild-a-paper) · [Check the shape](#check-the-shape)

## Map the evidence

When the notes mix protocols, failed explanations and results, copy the strongest claim privately and try to undermine it with the rest of the packet. Which condition would change its truth? Which observation distinguishes it from the nearest competing account? This usually finds the right unit for an outline. One experiment may support several claims and several experiments may jointly support one.

Use a reverse outline on the existing draft. Beside each paragraph write what a reader knows on leaving it, then what the next paragraph assumes. “Ran validation” describes work. “Short sampling windows alias the oscillation” makes a claim that needs evidence. If the next paragraph assumes a stronger proposition, either recover the missing argument or narrow it. Mark duplicated functions, orphaned observations and results introduced before their terms have meaning. Retain a second appearance when it changes function, as when an abstract announces a result and the discussion derives a consequence.

## Choose the opening

Lead with a theorem if the reader already knows the object and the advance lies in the exact domain, improved bound or new obstruction. Name the operative assumption early. Lead with a phenomenon if a counterexample gives the definition a purpose or two familiar quantities appear incompatible. A worked case can motivate a theorem. It cannot extend its domain.

For independent findings, draw separate paths from question to evidence. Parallel sections can share a measurement method while answering different questions. Use a shared heading or an explicit change of scale. Resist “therefore” when deleting the first section would leave the second argument intact. A chronological account is useful when allocation, an intervention or a choice made after seeing data changes what can be inferred.

## Rebuild a paper

Consider a sensor sampled at integer seconds. The lab book starts with two weeks of firmware tests, a calibration curve, a simulation at 100 frequencies and a late sketch of two sinusoids. The ideal model samples a cosine of unit amplitude and zero phase. At 0.2 and 0.8 Hz, even a perfect device returns the same sequence. A second test adds a reading at half a second. The two predicted values have opposite signs.

A draft titled *Development and verification of a sampling pipeline* opens with the firmware, reports calibration, lists simulations, shows the sketch in an appendix and concludes that faster sampling merits study. The reverse outline reveals a gap. Calibration addresses accuracy at a given instant. It cannot decide whether those instants distinguish the two signals.

| Element | What survives a different research history |
| --- | --- |
| Question | Can these readings distinguish the two frequencies? |
| Obstacle | Perfect agreement at sampled times can mask different continuous signals. |
| Insight | At integer seconds the two phases sum to a whole number of turns. |
| Evidence | The cosine identity gives identical samples. The half-second values have opposite signs. |
| Warrant | A rule given only the shared sequence must issue the same answer for both possibilities. |
| Limit | The extra reading separates this pair under the stated phase and amplitude assumptions. |

Recast the paper as follows.

**Title.** *Integer-second sampling confounds two distinct cosine signals.*

**Abstract.** “Unit cosines at 0.2 and 0.8 Hz with zero initial phase agree at every integer second. One additional reading at 0.5 s separates them in the ideal model. Longer observation on the original grid cannot do so.” State the limit here because the common misconception concerns duration.

**Introduction.** Start with the plausible remedy of observing for longer. Establish the distinction between accuracy and identifiability before describing the instrument. For a specialist theory audience the identity itself could open the paper.

**Results and figure.** Plot the curves and their shared sampled points first. For integer n, cos(2π·0.8n) = cos(2πn − 2π·0.2n) = cos(2π·0.2n). This supplies the step that a plot over ten seconds cannot. Then mark the half-second reading, where cos(0.2π) and cos(0.8π) differ in sign. A separate panel can show the calibration range if the paper makes a claim about physical resolution.

**Methods and support.** Give the clock settings, calibration and simulation grids where readers can reproduce them. Preserve any timing jitter that would break the integer-grid assumption beside the experimental comparison. Keep firmware tests with the supporting records unless a failure changes the usable data.

**Discussion and ending.** “For these signals the useful extra observation lies between clock ticks. More integer-second samples repeat the ambiguity.” Distinguish this exact statement from performance under noise or unknown phase. The narrower ending earns its force from the proof.

## Check the shape

For a Letter keep the pair, the identity and the altered measurement together. Cut the simulation tour first. In a longer article, a separate analysis of clock jitter could earn a section if supported by evidence. Read the headings and figure captions in isolation, then compare the scope a reader would infer with the title and conclusion. An inviting broad title is too broad if its most natural interpretation fails for a case the paper excludes.

## Test the new order

Reverse the sampling paper above at section scale before polishing a paragraph.

| Draft order and job | Revised order and reason for the move |
| --- | --- |
| 1. Equipment development promises improved resolution. | 1. Ask whether a second frequency could have produced the same record. This gives resolution a precise meaning. |
| 2. Calibration establishes small amplitude errors. | 2. Pair the two curves with the identity. Even zero error cannot separate them. The late sketch now precedes the long computation. |
| 3. A hundred simulated cases suggest ambiguity. | 3. Derive the half-tick prediction, then show the test. This comparison depends on the ambiguity result. |
| 4. A sketch hints at a remedy. | 4. Return to calibration to ask whether the predicted difference exceeds the instrument uncertainty. This needs an uncertainty estimate. Leave the physical question open without one. |
| 5. More measurements are proposed. | 5. State which sampling change resolves the pair. Archive the simulation grid with the computational method. |

The ideal identity and the calibration can be checked independently. Only the claim about instrument performance needs both. If the extra sample inspired the calculation, present the calculation as an explanation of that observation. Reordering sections cannot create a prospective prediction.
