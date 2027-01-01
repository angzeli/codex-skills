# Computational science

## Explain a change in weighting

Which unit has an equal chance of being drawn? Averages over users and over requests can lead to different engineering choices. Relate the extra weight to the direction and size of the difference.

Suppose two users send one and nine requests, respectively. For the first, the new scheduler adds 6 ms to every request. For the second it saves 2 ms per request. Giving each user equal weight gives a mean change of (+6 − 2)/2 = +2 ms. Across requests the change is (+6 − 18)/10 = −1.2 ms.

> The scheduler increased latency by 2 ms on average across users yet saved 1.2 ms per request. The saving accrued to the busier user, whose nine requests more than offset the other user’s single 6 ms penalty.

A reader can now predict that three such savings would exactly balance one penalty. Name the relevant sampling rule before recommending a design. If only aggregate scores are available, a change of weights alone may be insufficient to locate the source of a reversal.

## Find the comparison the model can lose

Begin with the scientific quantity or workload. A speedup matters when the output remains useful and the timed interval corresponds to a real decision. State the bottleneck as a testable constraint. If a change reduces bytes read and arithmetic together, timing alone cannot allocate credit. Compare against a variant that changes only one factor where such evidence exists. Otherwise leave the attribution open.

Suppose a solver spends 6 of 10 s in an update and 4 s in serial preparation. A prototype halves the update time. Before an independent run the team records a prediction of 7 s, conditional on unchanged preparation and no overlap. They then time five held-out jobs on one eight-core host with fixed threads, resident inputs and identical stopping rules.

> The update fell from 6 to 3 s on the calibration job. With 4 s outside the update, the model predicted 7 s per job. Across five new jobs the median wall time was 7.2 s (range 7.0–7.5), against 10.0 s (9.8–10.3) for the original solver. Preparation already accounts for most of the predicted time after the change.

Keep the measured components visible when testing the model. If a timed update took 3 s, say so separately from the prediction of 3 s. A forecast cannot supply a missing measurement. The ratio of medians is about 1.39. It need not equal the median paired speedup. If preparation had been estimated from these same measurements, call the calculation a decomposition after measurement. Retain both versions only when the earlier prediction is documented. Avoid treating proximity to a prediction as exclusion of other costs.

## Keep accuracy and coverage visible

For the five jobs, suppose each maximum absolute deviation from a double-precision reference is below a predeclared 0.02 K tolerance on the final grid. Give the norm, units, grid and reference beside the speed claim. This establishes agreement to that criterion. It gives no bound on unobserved intermediate peaks or on agreement with a physical temperature. If the model was tuned on all five, remove “held-out”.

If five jobs completed out of eight and the rest ran out of memory, name the three failures and the denominator before giving timings. Compare like inputs, state how baseline failures were handled and report reliability separately. A missing trial count is an author query. Never infer a success rate from the length of a timing table. A timeout may bound time from below when the stopping rule is known.

When an input changes, distinguish applying a fixed rule from rebuilding it. Trace each quantity that moves, including any change in the rule itself. For a continuity claim, explain why these changes combine continuously and state which parameters must stay fixed or away from a singular value. A smooth response to one argument alone may leave a jump in another.

When two settings give opposite decisions, tell the reader what must happen between them. If a continuous quantity lies on opposite sides of a fixed threshold, it must reach that threshold somewhere in between. Justify continuity over the whole interval where you make the comparison. Locating a crossing or ruling out others takes additional evidence.

## Decide when implementation belongs in Results

For a sliding sum of width w, recomputing every window reads w values per output. Keeping the previous sum and adding the entering value while subtracting the departing value requires two updates after initialisation. Show that recurrence when the contribution is cost independent of w per slide. State what storage is needed to access the departing value. Floating-point drift can make occasional recomputation part of the method. A library name alone explains none of this.

Conversely, move paths, build switches and scheduling details into reproducibility records unless they determine the comparison. Keep a compiler setting in the main argument if it changes precision or permits reassociation on only one arm.

## Check the proposed reach

Try changing the host, batch size or input distribution in the concluding sentence. A model might predict lower gain when preparation dominates, while evidence for another accelerator requires measurements there. Label each extrapolation. Verify cold versus warm start, timing boundaries, concurrency, variability and any preprocessing included in only one total. A table whose heading says “runtime” while its entries exclude transfers invites an end-to-end claim the evidence cannot support.

## Check the scope of the headline

A solver fails on test sets H, M, Q and W. H runs out of memory. The others miss tolerance. To explain the mechanisms, a writer leads with H and W.

> The solver failed on two test sets for different reasons.

That sentence readily reads as a complete count. Either give the actual count or lead with the contrast.

> The solver failed on four test sets. It exhausted memory on H and missed tolerance on M, Q and W.

> Failures had different causes. For example, H exhausted memory, whereas W finished with an unacceptable residual.

To check the revised opening, group the failure rows by solver and criterion, then list the distinct test sets. Repeated trials on H still represent one set. A check of the overall number of trials cannot validate this sentence. Reread the compressed abstract after every cut. Removing “for example” can turn a true illustration into a false tally.

## Audit a derived comparison

Compute the proposed quantity on one record. Which identities survive aggregation? For positive exposures, dividing mean output by mean exposure gives an exposure-weighted mean rate. Equal exposures recover the ordinary mean of rates. Varying exposures can change it. Ask whether the scientific decision concerns a typical record or a typical unit of exposure.

An identity involving totals cannot certify individual assignments. A claim about paired observations needs the pairing rule, enough data to follow it and a check of feasibility. When only marginal totals survive, identify the question that can still be answered. Keep scenarios under a chosen workload separate from observed operating records.
