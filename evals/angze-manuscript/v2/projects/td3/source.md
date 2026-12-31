## Drawer K / 19 May / definitions copied from the clean card

A record fixes f(0)=0, f(n)=S, f(1)=a and f(n−1)=S−b. The unknown is continuous and linear on each closed unit cell of [0,n], n an integer at least two. Its real slopes x_i, indexed from 1, start at a and end at b. Every increase x_{i+1}−x_i belongs to [0,C], C finite and nonnegative. No observation inside the unsupplied part, no noise, no distribution. Negative slopes allowed. A known vertical offset was subtracted. Only these grid polygons are targets. The error for a given record is the supremum over consistent curves of the maximum absolute vertical discrepancy anywhere. Choose one reconstruction from the data. We care whether requiring the output itself to satisfy the record costs accuracy.

Table ledger observations.csv uses exact fractions. S_min and S_max are attainable end rises for the given slope constraints at the two extremes. Width means greatest vertical separation possible at a common abscissa, first_widest_k is the earliest interior integer witnessing that separation, radius the smallest guaranteed error. NA marks an empty family. Row labels are identifiers, not successive trials.

## Loose sheet R / 7 May / why a straight join failed

For A the chord has slope 3 and misses the known first ordinate by 3. Even joining the two inner known points gives slopes 0,3,3,3,3,3,6 and illegal jumps. At knot 3 this latter guess gives 6 while an admissible ordinate is 1. Convexity alone permits that join. Fixing only monotonicity would make any cap at least b−a redundant, but the cap of 2 here changes both sides of the range. A single plausible interpolant tells little about the diameter.

## Black notebook 11 / 15 May / crossing argument

Set l_i=max(a,b−(n−i)C), u_i=min(b,a+(i−1)C). First reject unless 0≤b−a≤(n−1)C. Propagating from both ends traps every slope between these rails. Each rail itself starts and ends correctly and has increments in the allowed interval, since pointwise max and min preserve both monotonicity and the upper increment inequality. Hence totals between their sums are possible by convex interpolation, and nothing outside is possible.

Write clip_i(v)=min(u_i,max(l_i,v)). Two separate scalar fits to the same total S:

* p_i=clip_i(t+(i−1)C)
* q_i=clip_i(r)

Each fitted sequence obeys the increment rules by the same closure property. The sum moves continuously from the lower total to the upper as its parameter increases. For a finite exact construction sort the lower and upper rail values after subtracting the relevant offset at each cell. Evaluate the sum at successive distinct breakpoints and interpolate linearly between bracketing values. At equality use the breakpoint directly. Flat stretches cause no ambiguity in the vector since no component decreases. This also handles a lone distinct breakpoint.

Given any feasible x, the differences x_i−t−(i−1)C are nonincreasing. Clipping the proposed ramp toward the feasible interval can erase a sign but cannot reverse it. So x−p has positives before negatives when zeros are ignored. Its total vanishes, forcing all prefix sums nonnegative. For x−q the raw comparison with r is nondecreasing, reversing the prefix inequality. This is an order of cumulative heights only. Neither fitted slope vector generally bounds the other coordinatewise.

## Envelope M / 10 May / arithmetic in pencil

A, slopes in forward order

    p   0 0 1 3 5 6 6
    q   0 2 3 3 3 4 6
    gap 0 2 4 4 2 0 0

Gap is upper minus lower height after the cell. H subtracts 1/3 from cells 3 through 5 in both lists. Thus equal errors need not come from equal end rises. In E the ramp has three initial zeros, then 2/3, 8/3, 14/3, 6. Its competitor starts at zero, repeats 2/3 three times and finishes 2,4,6. Reverse either list and subtract each entry from 6 to obtain F. This operation preserves admissibility, reflects the height gaps and sends S to 6n−S. The identical widths there have a symmetry explanation distinct from A versus H.

G uses 0,0,0,2,4,6,6,6 against 0,2,3,3,3,3,4,6. B uses 0,0,0,3,6,6,6 against the discarded inner join from R. For I, even the last three slopes alone must contribute at least 12 and earlier slopes cannot be negative.

## Margin T / 21 May / second loss

Suppose instead the cells have known positive lengths h_i, and the permissible jump after cell i is bounded above by c_i≥0. These are absolute changes of slope, with no implicit division by distance. Outer data now give actual segment slopes, not unit differences. Put d_i equal to the sum of caps strictly before i. The reach condition uses d_n, and the rails become max(a,b−d_n+d_i) and min(b,a+d_i). Replace the ramp offset by d_i. Fit to sum h_i x_i=S. Every sign comparison survives multiplication by positive lengths, and the weighted prefixes are exactly the heights. Piecewise linear interpolation keeps the ordering everywhere.

For loss equal to the integral of absolute error over the entire domain, the two ordered extreme polygons force at least half the area between them by the integrated triangle inequality. Their average attains it pointwise in the bound. With gaps g_i at successive knots including g_0=0, area is the sum of h_i(g_{i−1}+g_i)/2. No normalization. A zero jump cap makes neighbors share a slope, so merging them adds their lengths and retains the two outside jump restrictions wherever present. Conversely subdividing a cell with a locked joint adds no freedom. A useful arithmetic shortcut when lengthening a cell is to check if the two previous fits have the same slope there. If so a common adjustment of the observed rise can keep both scalar parameters valid.

## Card P / 16 May / obstruction and equality

Let P and Q start at zero with slopes p and q. Between knots their separation is affine, hence largest at some knot. The same pair realizes every knot range simultaneously. Any deterministic rule gets identical input for P and Q. At a widest point the larger of its two errors is at least half the gap. The average polygon is feasible by convexity and stays within that bound of every target by ordering. No relaxation of the output constraint can improve the value. At positive width every optimal output must take the middle value wherever width peaks. Elsewhere an admissible polygon is optimal precisely when its knot heights lie between Q(k) minus the radius and P(k) plus the radius at all knots. Linear interpolation extends these inequalities.

## Returned slip / 23 May / what is unique?

A has optimal midpoint slopes 0,1,2,3,4,5,6. Raise only its second knot by 1/4. Slopes two and three become 5/4 and 7/4, all jumps still allowed. Errors there against the extremes are at most 5/4. At the tied widest knots 3 and 4 the output is forced to heights 3 and 6, respectively, yet either true polygon on sheet M remains possible. Even knowing the true height at knot 3 is exactly 3 would leave both midpoint variants possible. An optimal decision, a determined ordinate and identification of the entire target are three separate questions.

## Register L / 4 May / copied again after review

At C=1 in the seven-cell example the six increases must all equal one. A smaller cap violates reach regardless of S. At C=2 the lower rail reads 0,0,0,0,2,4,6 and the upper reads 0,2,4,6,6,6,6. Equality of total with either rail forces equality throughout by one-sided component differences. The lower limit is 12, not 10 as in the rejected request. When a=b only the constant slope works. For n=2 both slopes are supplied and their sum must match. For n=3 even a strictly intermediate total can determine the only missing slope. For example a=0, b=2, C=2, S=3 gives 0,1,2 although the allowed total interval is [2,4]. Interior membership alone is an unreliable ambiguity test.
