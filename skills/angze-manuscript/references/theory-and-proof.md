# Theory and proof

[Find the obstruction](#find-the-obstruction) · [Track dependence](#track-dependence) · [Connect computation](#connect-computation)

## Find the obstruction

Before editing a proof, reconstruct the difficult implication without reading past it. For an equality inferred from several bounds, try making just one bound tight. For example, if two nonnegative delays have minimum zero, one delay vanishes. To conclude both vanish would require another fact. If the argument only needs a zero delay, use the weaker conclusion directly. Check the same issue in the original notes, which can repeat the draft’s mistake.

Introduce a definition at the first distinction it enables. If an argument depends on counting overlapping possibilities, an example of overlap may make the definition cheaper to learn than a formal preamble. Place a familiar definition first when specialists need its exact convention to parse the result.

Suppose a circular array has n ≥ 3 sites and each sensor covers its own site and the two neighbours. A draft says “The optimisation gives an optimal arrangement. The proof is technical.” That hides the distinction between covering a site twice and covering two sites.

**Theorem.** The minimum number of sensors needed to cover all sites is \(\lceil n/3\rceil\).

**Transition to proof.** “Count distinct sites. Overlap can only reduce the number reached by a given set of sensors, so k sensors reach at most 3k sites. It remains to see whether rounding up compensates for the two ends of a partial block.”

**Proof.** Cut the circle between two sites and divide the line of sites into consecutive triples followed by at most two leftover sites. Place one sensor at the middle of every triple and, if necessary, one at the first leftover site. This covers the line and hence the circle using exactly the lower bound.

The counting argument is the obstruction. The arrangement supplies sufficiency. If the paper instead restricts admissible locations, check that every centre is admissible before retaining sharpness. A construction for infinitely many n can demonstrate equality along a subsequence without giving the minimum for each n.

## Track dependence

Read every claim of sharpness twice. First fix arbitrary admissible choices and prove the bound. Then exhibit a choice attaining it. Carry the quantifier into examples, captions and the informal explanation before the proof. For instance, a route from (0,0) to (2,1) by unit grid steps needs at least three steps. Two east and one north attain three. A west step followed by three east and one north takes five. Calling three “the length of any route” would turn the minimum into an invariant. To prove extra cost, separate the net displacement from the opposing moves a detour forces. A compulsory westward step costs two extra moves even when the destination is farther east than the start.

When a common factor drops out of an equality test, first give the signed difference with the factor intact. If each packet contains b sheets, two orders of m and n packets differ by b(m − n) sheets. The packet counts alone settle equality when b is positive, but a reader still needs b to recover the size of a discrepancy.

When a paragraph uses “choose”, note what is already fixed. A different choice for each input may be essential. For a family of maps with a common fixed point, convergence of each map under iteration says nothing by itself about alternating maps. Even the time needed by one map can depend on its initial condition. Keep the domain and permissible dependencies in the statement. Preserve an exceptional set of measure zero even if none of the examples hits it.

Ask whether a displayed object is the witness for every asserted property. A cheap design and a stable design can be different. A single example establishes existence. Attraction needs control of neighbouring trajectories, global attraction needs the stated domain and typicality needs a sampling law or precise topological meaning. A local linearisation may leave neutral directions undecided.

If a proof is long, identify the lemma whose removal breaks the main argument. Explain its role before moving detail. An SI opening could read as follows.

> To extend the estimate from a finite grid to the whole interval, we need a bound on the change between neighbouring evaluations. We first bound the derivative on each closed cell. The mean value theorem then controls each point by its distance from the nearer endpoint.

State continuity and differentiability where needed. A plot suggesting smoothness cannot supply them.

### Check the quantity on the right

Averaging can preserve a centre while changing almost everything about distances to it. If the desired estimate concerns the original data, expand the proposed bound first. Does it still contain the original deviations? Try a nonconstant input that the operation makes constant. A term measuring only spread after smoothing then vanishes.

For instance, consider two probability-weighted estimates of a function using some of the same observations. Suppose the estimates share weights of total mass \(s\), with \(0 \leq s \leq 1\). Remove exactly the shared weights from both. The residual weights on each side are nonnegative and sum to \(1-s\). For values in \([a,b]\), each residual sum lies between \((1-s)a\) and \((1-s)b\), so the estimates differ by at most \((1-s)(b-a)\). This also handles \(s=1\) without division. When a proof needs a squared bound, weighted Cauchy–Schwarz on the residual gives \((\sum r_j u_j)^2 \leq (\sum r_j)\sum r_j u_j^2\). Account for the residual mass before summing over outputs. Explain how the resulting weights compare with those in the claim.

## Connect computation

Suppose outward-rounded interval evaluation encloses every nodal value of a real function below or at 0.96 on a grid including both endpoints, with maximum spacing 0.02. An independent analytic argument gives \(|f'|\leq 3\) throughout. Then the main proof can say

> Each point lies within 0.01 of a node. The certified nodal upper bound of 0.96 therefore gives \(f(x)\leq0.96+3(0.01)=0.99<1\) throughout the interval.

Explain the coverage, arithmetic and derivative dependency in the proof. Record the exact domain, input representation, rounding guarantees, code version, verification procedure and any trusted libraries at the technical level needed to check the enclosure. If the derivative estimate is itself sampled, the proof has a gap. If the search only found an approximate maximum, label it exploratory. An exact finite enumeration needs a coverage argument even when rounding is irrelevant.

Read the conclusion once with the computational step removed. The remaining gap should match the precise proposition certified. Then check that no later sentence quietly turns an upper bound into an attained maximum.

## Carry the proof across sections

For a rule readers will apply to new instances, give the definition and the effect of one allowed operation together at the worked example. Which part changes and which part must stay fixed? A symbol defined several pages earlier saves space but can hide the reason the rule still applies.

When a proof leads to an enumeration, open the calculation with a short necessary and sufficient condition. Explain why it excludes all other cases before splitting into subcases. For instance, if a chain of six links can hold three nonadjacent marks, counting triples that fit proves little until we know why there cannot be four. Pairing consecutive links gives three disjoint pairs with at most one mark each. Marking alternate links attains three. To count maximum placements, each pair must therefore supply exactly one mark, and adjacent pairs must still respect the boundary between them.

In the sensor problem, explain why overlap might waste capacity before stating the covering bound. Give the count and a construction handling the final incomplete group together. A diagram for nine sites makes the grouping easy to see but hides the remainder. Use a nonmultiple as a check.

If an implementation additionally forbids some sensor locations, separate the surviving lower bound from the construction that may fail. Name the exact admissibility condition in the theorem. An appendix can verify that a supplied layout respects it, with the input list, certificate and checking rule. Decide whether the check covers this instance, a finite class or every permitted size. Read the discussion for a switch from existence of a layout for each size to one layout that works for every size.
