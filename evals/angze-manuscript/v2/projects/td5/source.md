# The cost of a return

### G / day 8 / correction on regularity

I withdrew the phrase “the long cycle has no minimizer.” Depends on the class. Our basic profiles have a continuous first derivative, including across the cut used to draw a period. For a stricter reading take smooth to mean infinitely differentiable. Even twice continuous differentiability already rules out some of the drawings. In the short regime the proposed arc arrives with nonzero velocity. Reflecting it makes a perfectly serviceable comparison drawing but a false example of a differentiable turn.

### B / day 2 / definitions copied from board

Time is dimensionless. Fix T positive and an integer m at least one. A real C¹ periodic function y with period T stays in [0,1]. Period need not be least. Require a cyclically ordered selection of 2m distinct times at which the values are alternately zero and one. Start the list at a zero and append its translate by T. This certifies at least m complete returns from zero via one. No monotonicity assumption between selected times. A flat stretch at one supplies no extra return. The selection is a witness, not prescribed timing.

Charge the entire period
A = ∫ (y'² + W(y)) dt,  W(s) = 4s(1−s).
The first term penalizes rapid change, the second residence at intermediate values. Both endpoints are free to hold. We were asked whether the same charge and period can conceal different shapes even at optimality. Time translation is immaterial. Keep the labels zero and one distinct.

### J / day 10 / auxiliary instrument

For a reference drawing p made of finitely many trigonometric pieces and holds, suppose the first derivative matches everywhere and the second derivative is bounded on the open pieces. The integral B of squared acceleration uses those open pieces. In the periodic smoothing and range restoration described at F, B converges to this piecewise value. Indeed integration by parts twice on the pieces cancels the boundary terms by continuity of p and p'. Thus the smoothed second derivative is the local weighted average of the ordinary piecewise acceleration. It stays uniformly bounded and converges uniformly outside any fixed small neighborhoods of the joins. Bound the neglected integrals by a constant times neighborhood length, then shrink those neighborhoods. The affine restoration divides acceleration by a factor tending to one.

For the free moving arc y = sin² t on [0,π/2], acceleration is 2 cos(2t). Its squared integral is π. Reversal costs the same. This instrument can therefore miss changes in the allocation of holds. The matching hypothesis matters. At a velocity jump of size j the second derivative of the convolution acquires j times the translated kernel in addition to the bounded part. The squared kernel integral is proportional to reciprocal width. Distinct jumps separate for small widths, mixed terms with the bounded part stay bounded. Range restoration cannot eliminate that divergence.

### D / day 4 / one price for every passage

Try adding the same nonnegative constant c to the running charge everywhere. Put g(s) = √(W(s)+c), and H(s) = ∫ from 0 to s of g(r) dr. On a selected leg with sign σ equal to the change of endpoint value,
y'² + W(y) + c = (y' − σg(y))² + 2σ(H(y))'.
After integration the last term gives 2H(1) even for a leg with reversals. Sum and deduct cT. This also records the exact excess over that particular lower bound as a sum of squared residuals. Vanishing requires the signed equation throughout each closed leg by continuity. The primitive is strictly increasing even at zero price in the sense that any two distinct arguments have distinct images.

### A / day 1 / rejected explanation

We first blamed extra expense entirely on unequal times between visits. But take T = 2π and one return. The stretched wave sin²(t/2) uses equal half periods. Its kinetic charge is π/4 and its potential charge π. A drawing with the same half periods can spend π/2 of each half at the departure endpoint and use the ordinary free arc for the rest. Its charges are π/2 each. Redistributing all the idle time to zero still gives the latter totals. At a plateau the choice of a marked visit can itself change the apparent leg durations.

### F / day 7 / constructing competitors

Set n = 2m, d = T/n, L = π/2. For d below L use the rising piece
p(t) = (1 + sin(2t−d)/sin d)/2, 0 ≤ t ≤ d.
It runs from zero to one with both endpoint speeds cot d. Its squared speed minus W is cot² d. Follow by time reversal and repeat the identical pair m times. For d at least L take the free arc and its reversal, each preceded by a hold of d−L at departure. Again repeat identical pairs. The identical cells matter for the following approximation argument.

Convolve periodically with a nonnegative smooth kernel supported in [−ε,ε] of mass one, obtained by scaling a fixed bump proportional to exp(−1/(1−u²)) inside (−1,1) and zero elsewhere. Subtract the period minimum and divide by the pre-subtraction range. Uniform convergence follows from uniform continuity, so the denominator tends to one. For small widths each repeated cell has both extrema after restoration. Choose a minimum and then a maximum cyclically within one cell and repeat the choices. These are valid witnesses even if the extrema move. The derivative before restoration averages the bounded piecewise velocities because the drawing is continuous. Off small neighborhoods of the finitely many seams convergence of velocities is uniform, and on those neighborhoods boundedness controls the squared integrals. Hence both charges converge. Smoothing an arbitrary sequence of unequal cells could lose required visits on normalization.

### E / day 5 / evaluating the price

Write a = √(1+c). Substitution u = 2s−1 changes 2H(1) into the integral of √(a²−u²) from −1 to 1. The circular segment gives √c + (1+c) arcsin(1/a). The corresponding transit time ∫₀¹ ds/g(s) is arcsin(1/a), including the improper endpoint case c = 0. For d below L choose c = cot² d, making that time d. Deduct cd per leg to get d + cot d. Otherwise use c zero, giving L per leg. The drawings at F exhaust the bound piecewise. No maximization theorem for the price is needed. At positive price differentiability at a global extremum forces zero speed, contradicting the residual condition.

### K / day 11 / register for the comma sheet

All durations and charges in the sheet are multiples of π except the column called offset, which is added in ordinary units to the action multiple. The column m is the requested minimum. Column k counts returns in the drawing. Families free and stretch use k identical pairs of rising and falling arcs, except that free allows holds. Zero and one columns give total holds in units of π, equally shared among visits of each kind in these records. Stretch means sin²(kπt/T), with kinetic charge k²π²/(2T) and potential T/2. Fast denotes the short comparison at F with k pairs. Its charge integrates open pieces. A zero hold entry says nothing about endpoint speed. The class column reports the strongest of continuous, C1 and smooth. These are symbolic calculations, no sampling error.

### H / day 9 / equality ledger

With zero price the signed equation enforces monotonicity. On the connected open interval of intermediate values for an ascent, arcsin √y has derivative one. Continuity fixes the length L and the initial phase. Descents reverse this solution. Only endpoint holds can fill unused time. Combine adjacent holds across witness marks, leaving one nonnegative duration per turn with sum T−nL. Every allocation works in C¹. At exact fit there is only the translated sin² wave, also smooth. Any positive hold joins zero acceleration to a moving side of magnitude two, excluding C². At exact fit the same acceleration matches through a turn. The number of complete returns at equality is exactly m.

### C / day 3 / inverse check revisited day 12

At fixed T the floor strictly increases with required count. Use the old price in D for a higher count and gain twice H(1) per added leg. Thus a charge strictly below the next floor excludes an additional return. At the next floor one must check attainment and class before claiming ambiguity. For T = 3π the charge 2π admits two free returns with holds in C¹. One return is also possible. Stretch alone at this period costs 5π/3. Instead compress one sine-squared cycle into duration bπ and hold at zero for the rest. Its charge in units of π is (b+1/b)/2, hence b = 2−√3 works. This join is C¹. The sheet omits this compressed witness. At T = 2π a two-return exact fit is smooth. A certificate based solely on the selected minimum cannot assume a fundamental period.
