# Scraps from the Marigold thermal tile simulation

[H | 19 June | replacement backing log]

Same printable face, weaker bond. Someone called B a repeat. Strike that. We deliberately halved the interlayer conductance without touching lateral spreading in either sheet, the external cooling law or the power scale. The first four swap runs repeat the blind patterns in order. We added the uniform and two long axial patterns after seeing the discrepancy. No perturbations here. On my screen the difference between opposite slants at (2,±1) stayed at sixteen even though both levels came down. For a repair calculation the shop wants to know whether one can just turn down the amplitude of the old correction, leaving its shape fixed. They'd also like to know whether improved agreement on this replacement would count as another blind win.

[B | 4 June | problem card]

All records are invented numerical outputs for a decorative paper laminate on an endless periodic test bed. Can we estimate the face sheet's in-plane heat conduction, including the sign of its oblique coupling, from the surface alone? A printer also needs thermal contrast for slanted patterns one step finer than our calibration set. The backing spreads heat but has no direct connection to ambient. The sole exterior loss is linear and acts on the face. No edges, through-flow or transients. Everything represents small departures from a warm uniform operating point.

Square repeat length 2π centimetres. Coordinates X right and Y up in centimetres. Impose a signed perturbation P cos(mX+nY) on the face, P = 60 W per square metre. Use the same cosine for the temperature readout, dividing its spatial inner product by the cosine's squared norm, including for zero mode. Report Z = P divided by face amplitude in kelvin, in W per square metre per kelvin. Large Z means weak contrast. Each CSV row is a separate deterministic mode solve. Negative n changes the slant when m is nonzero. Negating both indices gives the identical drive. Pattern stripes are perpendicular to the wave vector. No pixels or finite differencing in these runs.

[F | signed 10 June, before release | locked predictions]

The analyst sent these Z values in order (2,1), (2,-1), (1,2), (1,-2).

    face alone      49.333333  33.333333  40.333333  24.333333
    coupled         47.333333  31.333333  38.333333  22.333333

Score by mean absolute error in Z across those four with equal weights. Secondary practical check was set on the same date. For every one of the four, absolute relative error in predicted temperature amplitude against the released amplitude must be at most 5%. Use unrounded fits. No decisions about fine or swap patterns appear in the sealed message. A handwritten duplicate reads “local forecasts all two units up on coupled, sign gap identical.” Predictions refer only to original contact A.

[D | solver recipe circulated 7 June]

Put s = m² + n² and Q = a m² + 2c mn + b n². The face sheet conductance tensor in W/K is 0.0001 times [[a,c],[c,b]], accounting for the centimetre coordinate. The isotropic backing sheet conductance is likewise 0.0001 d. Let h denote exterior cooling and g the interface conductance per area, both in Z units. Face and back amplitudes U,V solve

    (h+Q+g) U - g V = P
    -g U + (g+d s) V = 0.

Eliminate V for fitting. Independent fabrication information available before fitting gives d/g = 1 in these scaled coordinates for A, without giving either magnitude. Compare the face-only model Z = h+Q with its extension by g s/(1+s). Use precisely the seven fit rows in both cases, no fixed intercept. Uniform is one observation like any other. Solve ordinary unweighted least squares in Z via double precision reduced QR and triangular solve, columns 1, m², n², 2mn, then optional s/(1+s). No regularization. Check positive cooling, positive definite face and positive g in the extension after fitting. Keep estimates to full precision until display. Archive rounds Z to six decimals, sufficient to reproduce the memo within 0.00001. Do not add a second observation by reflecting the whole wave vector.

[J | 22 June | discarded interpretations]

A colleague proposed explaining the poor local fit by a wrong face angle alone. Another suggested a single effective sheet with a spatially distributed cooling term. His operator maps each cosine amplitude to itself multiplied by k s/(1+s), added to ordinary exterior loss. This conserves the uniform component of the extra exchange and requires no explicit back temperature. We never recorded V. A possible new calculation would output V/U under known contact changes, or isolate the face numerically and drive it again. State what extra assumptions a rival model would need for such tests. No result from those proposed runs is in the archive.

[A | 3 June | design board, old version]

Originally we had just the uniform and four axial modes. Even perfect axial data never put the cross coefficient into either equation. The design team offered two extra slots. One sketch added (1,1) and (-1,-1), another (1,1) and (1,-1). Only the latter went into production. One off-axis level can constrain c if the radial model is trusted. The second slant lets us difference away any unknown common function of s. Beware of confusing reversal of a coordinate convention with changed material. When reporting principal directions take the larger eigenvalue's axis modulo 180 degrees from positive X.

[G | 13 June | generator unlocked after blind release on 12 June]

Reference inputs h=4, a=6, b=3, c=2, g=10, d=10 for A. For each pattern invert the two by two system exactly, convert to Z, then add a prescribed stress sequence in Z units before rounding. In fit order the additions were 0, +0.08, -0.08, -0.02, +0.02, 0, 0. Blind order used +0.10, -0.10, +0.20, -0.20. These are deterministic perturbations, neither replicates nor draws from an estimated distribution. The calibration vector was deliberately chosen to cancel in the normal equations. Test how representative this recovery is. For instance add 0.20 to just the positive diagonal fit reading and subtract 0.20 from the negative one, leaving all other readings and settings otherwise unchanged. Track the new forecast gaps and calibration residuals. Another concern is a shared multiplicative error in P used only for conversion to Z, which would affect all coefficients together.

[E | 9 June | arithmetic on envelope]

For checking QR, decompose face terms into mean slope times s, half-difference times m²−n², and the signed interaction. On this calibration design the last two columns are orthogonal to each other and to every radial column. Shell multiplicities for s = 0,1,2,4 are 1,2,2,2. Sum s = 14 and sum s² = 42. Fitting just the missing 10s/(1+s) by intercept and slope gives 52/21 and 11/7. The mean of the two axial readings at s=1 was 13.5, at s=4 it was 30. A local line through uniform and the first axial mean would give 42 at four. That two-point construction never entered the forecast.

[I | 17 June | extrapolation desk]

Fine rows were generated clean after release to see whether a result on one shell persisted. For s=9 the local error is larger in temperature percentage on the vertical mode than the horizontal even though their Z errors match. In the long-wave approximation ds much smaller than g, the hidden contribution behaves like ds. In the opposite limit it approaches g. If every nonzero probe lies far into one regime, discuss what could be estimated stably, distinguishing an exact degeneracy of an approximate model from weak numerical information. The board also asked about removing the fabrication constraint. For shell means after subtracting h and dividing by s, the implied curve is a constant plus d/(1+r s), r=d/g. Compare consecutive drops at 1,2,4. Consider dropping the entire s=2 shell and retaining only the axial means and intercept. An exact family fitting those remaining means would be more informative than optimizer warnings. No fabrication uncertainty distribution was supplied.
