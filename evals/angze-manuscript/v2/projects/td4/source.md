# The midpoint circle drawer

[Blue card, 18 May, corrected transcription]

Fix the marked segment AB. Its midpoint O is the centre of a prescribed circle on which C must lie. Demand a prescribed positive radius for the circle tangent internally to the three sides of ABC. The little circle can move. We know neither its centre nor its point of contact with the base. Count actual apex positions in the designated open half-plane above AB, keeping A and B fixed individually. Then consider forgetting left and right. Only finite noncollinear triangles enter. A perpendicular foot outside the segment is legal. The drawing instruments in the separate question are an unmarked straightedge and compass with finitely many operations, given the base and the two lengths.

[Calculation slips, 24 May, filed backwards]

Use half the base as unit throughout, even for the inradius r and midpoint distance R. Squared columns divide physical squares by the square of that unit. Place A at (-1,0), B at (1,0), C at (X,H). From the sides 1+d+z and 1-d+z in order AC, BC, subtraction gives X=d(1+z). Addition gives

R² = (1+z)² + d² - 1 = (1+z)² - r² - 2r²/z.

The factor 1+z was missing on the first tracing of X. On E the contact lies two thirds of a unit from O and the altitude lands exactly at an endpoint. The tracing put it inside. F provides a stronger check, with squared foot distance 8/3 even though the contact remains strictly interior.

[Folder legend, 2 June]

The CSV collects exact worked inputs and auxiliary values, one record per pair of prescriptions. No frequency interpretation. NA means no such triangle. For K, root denotes the unique admissible z from the distance equation and derived instructs substitution in the same formulas as for numerical entries. Squares suppress the reflected copy. H is positive altitude. The rows were chosen for exact checks, mostly by prescribing z first. A and L came from rejected sketches. K was deliberately chosen from simple circle data instead. The letter H also labels one record.

[Notebook leaf 3, 20 May]

Denote the equal tangent lengths from A by x, from B by y and from C by z. Equality follows by joining the centre to the contact points and comparing right triangles. Thus x+y=2 and the semiperimeter s is 2+z. Write x=1+d, y=1-d. The base contact has signed coordinate d. Area equals H by the base convention and equals rs by subdivision about the incentre. Heron's identity gives area squared sxyz. Hence

r² = (1-d²)z/(2+z).

One can bypass Heron by expanding H²=(1+d+z)²-d²(1+z)²=(1-d²)z(2+z). This route also checks the earlier subtraction independently of any assumption about acute angles.

[Margin in pencil, undated]

Try simply drawing C where the prescribed circle cuts the horizontal line of height twice the inradius. Impossible. H exceeds 2r by rz. Even the strict test R greater than 2r accepts A since 1/2 exceeds 4/9. The extra height is forced by the apex tangent. Taking the incircle centred over O fixes d at zero and discards all asymmetric possibilities. The two shortcuts fail for different reasons.

[Bench book, 26 May]

For positive finite z, r must be below one. At r=1 even the limiting symmetric construction would need infinite height. Below one, d²=1-r²-2r²/z is nonnegative exactly from z₀=2r²/(1-r²) onwards and always less than one. Start with any such z and take either sign of the square root. The three lengths 2, x+z, y+z satisfy all strict triangle inequalities because the three differences of two sides' sum and the remaining side are 2x, 2y and 2z in some order. Intersect circles about A and B with the indicated side radii and retain the upper intersection. Its tangent lengths are recovered by taking semiperimeter minus opposite side. Thus the inradius check works in reverse. Equivalently plot X and H directly and check the side squares.

The distance square increases continuously without bound on this domain. Both 2z+z² and d² increase. At the first point X vanishes and R=H=2r/(1-r²). Thereafter two distinct signs give opposite nonzero X and equal heights. A root can be located to arbitrary accuracy by doubling an upper trial from z₀ until it brackets the desired square, then bisecting. Treat initial equality separately. Infinite refinement and finite instrument operations are different claims.

[Angle audit, 30 May]

Dot product at C equals R²-1. At the ends the products are 2(1+X) and 2(1-X). So the apex transition, if accessible, occurs at R=1. In the distance equation R²-1=(z+2)(z²-r²)/z. The threshold z=r belongs to the domain precisely when r is at most √2-1. At equality only the symmetric member has a right apex. For larger r the entire family has acute apex angles, including members with an obtuse base angle.

The absolute foot coordinate increases strictly from zero to infinity since both factors increase and the limiting absolute contact offset is positive. At a right base angle the legs have lengths 2 and H, with hypotenuse √(4+H²). Hence 2r=2+H-√(4+H²), or H=r(2-r)/(1-r). Substitution gives z=r/(1-r). This exceeds z₀ since their difference is r/(1+r). The corresponding R² is one plus the square of that height. An alternative check sets |d|=1-r because the tangent from a right vertex is r. Neither unsigned prescription selects which endpoint. Beyond this value the obtuse angle moves from one endpoint to the other under reflection. If strict interior projection is imposed afterwards, delete equality and everything beyond it.

[Loose ticket, 1 June]

G puzzled the illustrator. Its smallest possible midpoint distance already exceeds one. At that minimum the two base angles are acute by symmetry and the apex is acute too. Compare B at its own minimum. In D the squared coordinates sum to 49/75 + 16/25 = 97/75. In J the endpoint height is 7/12, giving 1+49/144. The three endpoint examples have different midpoint distances. A single universal outer cutoff inferred from E would spoil the other two.

[Instrument ledger, 4 June]

Conditional on rational r and rational R² in the feasible range, clearing the distance equation gives the monic cubic

z³ + 2z² + (1-r²-R²)z - 2r² = 0.

A rational root anywhere splits off a linear factor, leaving at most a quadratic even if that root itself is useless geometrically. Select the admissible root and recover the remaining lengths by arithmetic and square roots. These operations are available using similar triangles and the geometric mean in a semicircle. Conversely C would give z from the side sum. With the normalized base placed on rational coordinates, input R needs at most one square root. Line intersections use linear equations and circle intersections reduce by subtraction to a line and a quadratic. Successive coordinate fields therefore have total degree a power of two over the rationals by multiplication of degrees. Any contained element has degree dividing that total by the same rule. A cubic without a rational root is irreducible, ruling out every root. No general converse about arbitrary degrees is needed.

[Second hand, same ledger]

For K clear denominators to get 9z³+18z²-5z-2. Test residues 0 through 6 modulo seven. None vanishes. A reduced rational root would have denominator dividing nine by clearing its own denominator, so reduction would be legitimate. Compare D with the same r and the same angle class. Its listed rational z gives a finite construction although the horizontal coordinate needs a radical. Both trials begin with constructible lengths. If the inputs themselves carry more algebraic information, the rational field argument needs rechecking. A device allowed to supply intersections with arbitrary cubic curves would also change the question.
