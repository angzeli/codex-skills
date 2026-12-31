# Carriage playback study | loose records

All records belong to a fictional numerical design exercise. Dates are internal to the scenario. The chronology describes a simulated research process. There are no measurements from hardware.

### K7 | 18 May | objection from the motion desk

“The blue trace is beautiful at the right edge. Why pay for another refinement?” Blue meant the three-stage run at 900, original load. The desk had plotted only the slow coordinate at shutdown. Someone else sent the total energy trace. They were looking at different objects again. The order sheet from March still applies. Keep both shutdown columns in the export so we can reconstruct what each person could have seen. The screen showed no intermediate stages.

### A2 | 4 March | model card

A frictionless planar carriage of unit mass rides on crossed linear guides with independent restoring springs. The plotting head sits at the carriage centre. Use dimensionless time in units of the inverse soft angular frequency and lengths in units of the initial soft extension. The axes are physical guide directions. No gravity component in the plane, coupling, forcing, contact or heat exchange. Coordinates x,y and velocities u,v satisfy x'=u, y'=v, u'=-x, v'=-r²y. Release from (1,A,0,0) in that order. The reference position is (cos t, A cos rt), reference velocity (-sin t, -Ar sin rt). Twice the mechanical energy is x²+u²+r²y²+v². Nominal r=6 and A=0.002. Small transverse travel matters because each slide has its own position tolerance.

### H4 | 10 May | sealed prediction slip, before opening finer runs

Only base budgets 300, 450, 600 and 900 have been seen. I predict C will pass both guide position checks at 1200 and V will miss at least one. At 1800 I expect both to pass. I also predict C will carry its 1200 pass over to the replacement spring r=8 with the original release. Hold T=24 throughout. My numerical wager for 1200 uses the larger position discrepancy at 900 multiplied by (900/1200)^p, with p=2 for V and 4 for C. That gives about 0.000393 and 0.000323 respectively. For the replacement I assumed the slow travel sets the scale since almost all the energy is there. No speed wager. Keep this slip even if the spring guess fails.

### C9 | export dictionary, revised 24 May

Each row of observations.csv describes one deterministic path. T is duration, r and A are model inputs, B counts fresh vector forces after startup, steps counts complete advances. V and C are method identifiers. At every completed advance compare with the analytic solution at the corresponding nominal time. Record the maximum absolute x discrepancy as slow, the maximum absolute y discrepancy as fast and the maximum absolute v discrepancy as speed. Energy is stored under energy as the largest absolute change divided by initial energy. The field common holds the larger of the two position maxima restricted to times shared by the matched V and C paths. Use every third V output starting with number three and every C output. The two end fields are absolute position errors at T alone, in axis order. Include the final state in all scans. Initial errors vanish. No averaging across axes or runs. Ten significant digits for nonzero diagnostics, unrounded values for internal decisions.

### B6 | 12 March | signed order

For a full playback T=24 choose the smallest listed budget per method meeting an absolute discrepancy of at most 0.000350 on each guide over its delivered states. Compare those costs. Only tested budgets are offered. Report a tie if appropriate. No interpolation service is being sold. The drawing office also wonders about requiring transverse speed error at most 0.00200 in addition to both position tests. Keep this option separate. The customer has no stated requirement for energy, for intermediate stage positions or for uniform error between delivered states. A future controller may need a smooth path there. No reconstruction rule has been selected.

### M3 | scratch algebra recovered after the coarse failure

For one axis of frequency w use the state (q,velocity/w). A signed substep with z=w times its duration has rows
(1-z²/2, z) and (-z(1-z²/4), 1-z²/2).
Multiplication gives determinant one. Time reversal of a palindrome flips the signs of the off-diagonals and gives the inverse, hence equal diagonals d. The characteristic equation is L²-2dL+1=0. Starting at rest, successive positions obey q[j+2]=2d q[j+1]-q[j] with q[1]=d q[0]. For |d| below one take θ=acos d. Then q[j]=q[0] cos(jθ), while scaled velocity is q[0] times the lower left entry times sin(jθ)/sin θ. Check repeated roots separately before making claims for arbitrary initial velocity. For V, θ=2 asin(z/2) for positive small z. For C use the product at az,bz,az where z refers to a complete advance. The identities 2a+b=1 and 2a³+b³=0 are useful in expanding the product. To recover the leading phase defect compare its diagonal with cos z through degree six and divide the difference by -sin z to leading order.

### D1 | 28 March | implementation handoff

Set N=B for V, B/3 for C and h=T/N. V performs one velocity Verlet substep of duration h. C performs three in order with durations ah,bh,ah where a=1/(2-2^(1/3)) and b=1-2a. The middle duration is negative. Each substep of length s adds s/2 times the current acceleration to velocity, drifts both positions by s times updated velocity, evaluates the new vector acceleration and adds s/2 times that acceleration to velocity. Carry that acceleration forward even across output boundaries. Both start with one extra acceleration evaluation. Charge a vector call equally regardless of duration or sign. The accounting models an expensive common force routine. We did not time this cheap diagonal example. Output and reference computation are free in this convention.

Use binary64, ordinary scalar operations, no adaptive changes, t=j*h from integer j, standard sine and cosine in radians. Form accelerations from current positions only. Complete all stages before scoring. Independent restarts at every budget. No truncation of large excursions. Print diagnostics in general format. Equal numbers of macro advances would buy different amounts of force work.

### J2 | 21 May | failure ticket and duplicate notebook line

Added B=270 after the finer tests. At this setting the C fast axis has z=1.6 and product half trace 1.07946186. At 300 the corresponding pair is 1.44 and 0.71971399. A copied printout reads “270 C transverse residual 3.02e12, longitudinal 7.92e-3”. With zero transverse release the transverse columns stayed zero even at 270. Our diagonal implementation injects no cross-axis noise. Do not infer robustness to perturbations from that control.

### F8 | analyst's margin, 23 May

For the base fast axis I get N(θ-z) for C approximately -9.703, -2.817, -0.5264 and -0.1636 radians at 450, 600, 900 and 1200. These are accumulated angle differences without reducing modulo a turn. The identity cos P - cos Q = -2 sin((P+Q)/2) sin((P-Q)/2) may help interpret the nearly level stretch of transverse errors. A ceiling on displacement difference need not bound the velocity difference by the same factor in scaled units. At 300 the C speed residual even exceeds twice the exact peak speed. Check the matrix coefficient before suspecting the reference routine.

### L5 | changes ledger, 25 May

The base grid was extended on 14 May through 3600. The wide runs change only the transverse spring stiffness to 64. The double runs change only the initial transverse extension to 0.004. Short runs halve both duration and budget relative to base 900 and 1200, preserving step lengths and the entire first half of each path. Quiet runs remove the transverse excitation. These are controlled recalculations, not independent samples of manufacturing variability. The spare spring was tried on 16 May, the release changes and shorter playback after the desk meeting. No trials with mixed initial velocities.

### P4 | unsigned tolerance worksheet

At fixed r, duration and grid the fast position sequence and its velocity follow from repeated multiplication by a matrix independent of A. Reference states scale the same way. Check which limits on A would apply separately and jointly before quoting a release allowance. Total relative energy has an A-dependent denominator. For a check on refinement use log(error at smaller budget / error at larger budget) divided by log(larger budget / smaller budget), tracking which coordinate supplies the maximum. A sampled maximum can move with the grid even when both underlying paths are regular. The shared-output check discards some delivered V states and does not provide continuous monitoring.
