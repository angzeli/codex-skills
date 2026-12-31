# Choices in context

These invented cases illustrate decisions. Their phrasing has no special status.

- **Theory** · [Parity](#parity) · [An excluded endpoint](#an-excluded-endpoint)
- **Computation** · [A memory tradeoff](#a-memory-tradeoff) · [A choice made in time](#a-choice-made-in-time)
- **Experiment** · [A useful blank](#a-useful-blank) · [A figure with two jobs](#a-figure-with-two-jobs)
- **Synthesis** · [Study definitions](#study-definitions) · [A test worth proposing](#a-test-worth-proposing)
- **Across sections** · [Main text and SI](#main-text-and-si) · [A local repair](#a-local-repair) · [Leave it alone](#leave-it-alone) · [A longer argument](#a-longer-argument)

## Parity

**Evidence.** Each move flips exactly two distinct lamps. Every pair is allowed. Initially all lamps are off.

**Draft.** “Exhaustive trials failed to produce the pattern with one lamp lit.”

**Revision.** “A move changes the number of lit lamps by −2, 0 or 2. Starting from zero, the count stays even, so no sequence can light exactly one lamp.”

The invariant extends the observation beyond any search depth. “Every move changes the count by two” sounds simpler but misses the case of one lit and one unlit lamp.

## An excluded endpoint

**Evidence.** For 0 < x ≤ 1, the cost is 1 + x. The draft announces a minimum of 1.

**Draft.** “The optimal setting brings the cost down to one.”

**Revision.** “Costs approach 1 as x decreases to zero. Every admissible setting still costs more than 1.”

The endpoint is missing. A sequence approaching the infimum cannot serve as an admissible minimiser.

## A memory tradeoff

**Evidence.** A dense real array has n² entries. The algorithm needs only the current row and its predecessor. The output is one scalar. Rows are generated on demand.

**Draft.** “The new version uses an efficient pair of buffers.”

**Revision.** “Once row i is complete, row i − 1 can be overwritten while forming row i + 1. Two rows of n entries therefore suffice for the recurrence.”

The dependency explains the saving. “The algorithm now runs in linear time” confuses storage with work. The algorithm still forms n² entries.

## A choice made in time

**Evidence.** After seeing errors on ten pilot maps, investigators fixed a smoothing radius of three pixels. They then processed six untouched maps. The mean error on these six was 2 m.

**Draft.** “We selected a three-pixel radius and validated the method on sixteen maps.”

**Revision.** “Errors on ten pilot maps guided our choice of a three-pixel radius. We fixed that radius before processing six further maps, on which the mean error was 2 m.”

Chronology identifies the independent comparison. Pooling the pilot and subsequent maps would change what the estimate measures.

## A useful blank

**Evidence.** A solution and a solvent blank both emit at 510 nm under identical excitation. The solution’s integrated signal is twice the blank’s. No spectral separation was attempted.

**Draft.** “Emission at 510 nm confirms formation of the product.”

**Revision.** “The solution gave twice the integrated signal of the solvent blank. Both emitted at 510 nm, so the peak position alone cannot identify the product.”

The blank undermines specificity while preserving a difference in intensity. “The product accounts for half the signal” assumes additive, unchanged background and exclusive attribution of the excess.

## A figure with two jobs

**Evidence.** Open circles are individual measurements at each imposed pressure. The line is a model fitted only up to 3 bar. Above 3 bar all five observations lie below its extrapolation.

**Draft.** “Figure 4 presents the data and the fit.”

**Revision, Results.** “Above 3 bar the model overpredicted all five measurements (Fig. 4). The departure appears outside the pressure range used for fitting.”

**Revision, caption.** “Figure 4. Flux versus imposed pressure. Open circles show individual measurements. The solid line gives the fit through 3 bar and the dashed line its extrapolation.”

The reader can now distinguish failure on extrapolation from residuals inside the fitting range. Five signs alone supply no cause.

## Study definitions

**Evidence.** Fictional record U reports a 5 min induction period to the first detectable bubble. Record V reports 12 min to sustained bubbling for a full minute.

**Draft.** “U and V disagree by seven minutes on the induction period.”

**Revision.** “U timed the first detectable bubble (5 min), whereas V required a full minute of sustained bubbling (12 min). These endpoints can occur at different times in the same run.”

The definitions permit the difference. Without traces one cannot say how much of it they explain.

## A test worth proposing

**Evidence.** In fictional study J, polishing and drying were applied together before a lower friction coefficient was observed. Study K reports a lower coefficient after polishing in dry air. Humidity during polishing in J is unknown.

**Draft.** “The literature establishes polishing as the sole cause of the decrease.”

**Revision.** “Friction decreased after polishing in dry air (K) and after combined polishing and drying (J). To separate the effects, we propose comparing polished and untreated surfaces at each of two controlled humidities.”

The authors own the proposed comparison. It lets readers see why neither report establishes an effect independent of humidity.

## Main text and SI

**Evidence.** For nonnegative weights summing to one, every input lies between a and b. The paper uses this fact to bound a blended reading.

**Draft.** “The blended value is valid by Eq. S6.”

**Revision, main.** “The blend stays within the input range because it gives each reading a nonnegative share of a unit total. Supplementary Note 6 derives the bound.”

**Revision, SI.** “To bound the blend, multiply each inequality a ≤ xᵢ ≤ b by its weight wᵢ ≥ 0 and sum. Since Σwᵢ = 1, the two outer sums reduce to a and b. This proves a ≤ Σwᵢxᵢ ≤ b.”

The sign condition belongs in the claim. Weights 2 and −1 sum to one but take readings 1 and 0 to 2.

## A local repair

**Evidence.** Only the second sentence can change. Ten specimens were inspected by eye, with no microscopy.

**Draft.** “We inspected ten seams. All were free of cracks.”

**Revision.** “We inspected ten seams. No cracks were visible to the unaided eye.”

The first sentence remains byte-for-byte intact. Observation now limits the exclusion. Avoid adding a list of hypothetical defects to a local correction.

## Leave it alone

**Evidence.** Turning a knob through one full revolution advances a stage 1 mm in unidirectional travel. Reversal introduces backlash.

**Draft and retained text.** “A full turn advances the stage by 1 mm. After a reversal, the knob first takes up the slack.”

The contrast explains why a turn count can fail. A further summary would repeat the point. A numeric correction for backlash would require an unreported measurement.

## A longer argument

**Evidence.** A 10 L tank starts full. Inflow and demand are both 2 L/min on average over ten minutes. Inflow is constant. Demand is 4 L/min for the first five minutes and zero thereafter. Outflow is limited by available water. A second schedule reverses the two demand intervals. Overflow is discarded. Demand at an instant can use that instant’s inflow.

**Draft.** “Both schedules balanced supply and demand. The storage simulation was repeated at several time steps. The schedules behaved differently, which may reflect timing.”

**Revision.**

> Each schedule calls for 20 L and receives 20 L of inflow over ten minutes. The tank can carry only 10 L from one part of the cycle to the next.
>
> With demand first, the tank supplies the 2 L/min shortfall for five minutes and just empties. The remaining five minutes refill it. All demand is met.
>
> With demand last, the first 10 L of inflow spills from the full tank. The tank still holds 10 L when demand begins. Together with the next 10 L of inflow, that reserve again meets the entire demand, but the tank ends empty. The schedules differ in the reserve they leave for the next cycle.

The extra space prevents a tempting error. Spillage need not imply unmet demand during the measured interval. The full initial tank supplies the missing term in the balance. The ending makes clear why a subsequent interval could differ without claiming to have simulated it.

## Rebuild the schedules paper

The draft title *Verification of tank schedules* and an abstract listing time steps would promise a numerical study. A polished shortcut, “Spillage left customers short,” would misstate the result. Start with the decision the supplied balances actually resolve.

**Title**

Equal delivery can leave unequal reserves

**Opening**

“Two ten-minute schedules deliver all 20 L requested. Only the schedule with demand first ends with a full tank. What happens to the same inflow when demand comes later?”

**Results**

Use the two balances above. Pair the volume traces with demand times. In the caption give starting volume, capacity and the time origin. Label the overflow separately so the drop in available water cannot be mistaken for a delivery failure.

**Methods**

Account for initial stock, inflow, withdrawal, overflow and final stock over each interval. Keep the time-step study with the numerical checks. Its role is to check the calculation against the balance.

**Ending**

“Delivery over this interval cannot distinguish the schedules. A requirement to retain water at the end can.” Without a reserve requirement the paper has no basis for ranking them overall.
