# Technical note | When residue labels suffice

Keep the ordinary rows of the construction in the Letter, with arithmetic modulo an integer r at least two. A row is specified by a residue s and contains all r intercepts b. Take a distinct blue flag for each row. A display in that row takes the red points (x, sx + b) as x runs through the residues. The vertical row, if selected, uses the sets of points with fixed first coordinate instead. Count even this row against the allowance a.

For two ordinary rows s and t, a common point requires

$$
(s-t)x \equiv c-b \pmod r.
$$

Write d for the greatest common divisor of s minus t and r. If d does not divide the right side there can be no solution. Otherwise division by d leaves a congruence with an invertible coefficient modulo r/d. Its unique solution class lifts to d classes modulo r, each giving a different point. Thus for complete ordinary rows the necessary and sufficient condition is that every difference between selected slopes be a unit. Necessity already follows by taking equal intercepts. Vertical intersections impose no further condition because a first coordinate determines the ordinate on every ordinary graph.

Let p be the smallest prime dividing r. Reducing the slopes modulo p must keep them distinct, so this recipe permits at most p ordinary rows. Conversely the consecutive slopes from zero through p minus one have nonzero differences of absolute value less than every prime divisor of r. They therefore work together. The extra row raises the recipe limit to p + 1.

For an audit of [Table 1](caption.md), a defective pair of rows has r choices of b and r/d compatible choices of c for each b. Each compatible pair contributes once to the multiple column, irrespective of d when d exceeds one. All remaining pairs across those rows contribute to zero. Within one row, disjointness of the red sets leaves just the blue overlap. This calculation assumes entire rows. A selection of individual intercepts need not sample the same proportions. The restriction on row count concerns these residue graphs alone and provides no exclusion for other ways of choosing partitions of the red flags.
