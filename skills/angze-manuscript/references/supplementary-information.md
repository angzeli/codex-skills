# Main text, Methods, End Matter and supplementary information

## Decide what must travel with a claim

Check the supplied venue instructions first. Some Letters have a technical End Matter section. Other venues reserve it for declarations. Preserve the actual names, word limits, permitted dependencies and section order. If the venue is unspecified, keep the manuscript’s existing division and explain any consequential ambiguity separately.

Ask what a reader could wrongly infer if a detail disappeared. An exclusion that changes a rate, a boundary case that defeats a theorem and a constraint that explains a comparison all belong with their claims. A derivation may move when the main text retains the decisive idea and scope. A novel protocol can deserve space in Results even if its exact settings live in Methods.

## Link a result to a proof

Suppose the supplied Letter format allows a short technical argument in End Matter and a full derivation in SI. A draft says “The bound follows from S4.” A reader cannot tell whether S4 establishes a local estimate, an assumption or the whole claim. Give the dependency before the address.

**Main text.** “A bounded rate of change limits how much signal can escape detection between readings. With samples at both endpoints and gaps of at most h, the continuous peak exceeds the largest sampled value by at most Lh/2 when the absolute slope never exceeds L. The nearest-sample argument is given in the End Matter.”

**Figure 2 caption.** “Open symbols mark readings at both endpoints and within the interval. The shaded band extends Lh/2 above the highest reading. Horizontal brackets show the largest time gap h.” Use this caption only for a panel displaying these features.

**Technical End Matter.** “Every time in a sampled gap is within h/2 of a reading. The slope bound therefore limits the increase from that reading to Lh/2. The derivative estimate needed for our signal model follows from its coefficient bounds (Supplementary Note S4).”

**Supplementary Note S4.** “We bound the slope used in the peak estimate. For the finite sum f(t) = Σ aⱼ sin(ωⱼt + φⱼ), differentiation gives f′(t) = Σ aⱼωⱼ cos(ωⱼt + φⱼ). Since each cosine has magnitude at most one, we may take L = Σ |aⱼωⱼ|. Frequencies here are angular frequencies in radians per second.”

If the last reading precedes the end of the interval by h, the last point can be h away from a sample. The half-gap bound may fail there. Return the endpoint condition to the main claim even if S4 is impeccable. If the venue requires self-contained proofs, keep the short derivative calculation in the article too.

## Let readers check a comparison in place

A value in a table and a rule several pages away can both be correct while leaving the calculation hard to follow. At the point where the result matters, identify the exact inputs and work one instance.

> The roll feeds 12 cm per turn. For the 86 cm strip in row F, seven turns supply just 84 cm, so the operator needs eight complete turns. With a continuously adjustable feed, the final 2 cm would suffice.

This makes the rounding rule visible where it changes the answer. For a reported discrepancy, carry the reference value and the value being checked into the worked subtraction. State which is subtracted and where both values came from. When work depends on order, show the sequence and the point at which work stops. When two feasible explanations share the same summary, show why each meets the limiting constraint. Use the same names for inputs in the worked passage and its source. Give a local label or specific row reference if similar expressions recur elsewhere.

For several competing choices, try one line per decision in a small table. Give shared conditions and units in its heading. In each row name the source record, show the calculation against the declared threshold and explain the consequence for the choice. If a different assumption changes the choice, put the changed step next to the original. Check that the row and heading together explain the decision without a search through the surrounding narrative.

## Give reproducibility a usable scale

A compact Methods passage for a separate synthetic study could read

> We formed one spectrum per run by subtracting the median of the first 20 dark frames from each subsequent frame, pixel by pixel, then averaging the 80 corrected frames. We retained all 12 runs and estimated dispersion across the 12 spectra.

A technical supplement can specify detector settings, missing-pixel handling and calibration data, then show how to reconstruct one plotted quantity. Keep environment files, versioned inputs, scripts and full execution records with the reproducibility deposit. Preserve versions and access conditions needed to find them. A list of file names without the transformation and sampling unit cannot replace Methods.

For declarations, use only supplied funding, contributions, conflicts, approvals, consent and data or code availability. An absent declaration is a query. Never turn silence into “none”, an accession into public access or a planned deposit into an existing one.

## Inspect both directions

Read the main claim while covering the supplement. Then start at the SI heading and ask which object, assumptions and result it refers to. Follow labels in both directions after moving material. Preserve the source macros, bibliography keys, units and naming of figures, including any separate numbering scheme. If an SI correction requires an unauthorised main-text edit, identify the exact affected claim outside the deliverable.
