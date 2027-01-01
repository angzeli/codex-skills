# Loose papers from the guide-fold study

### Drawer F / area worksheet, day 12

The cutting template was never used. “Area” means the amount of original sheet lifted, measured once before turning, even where the flap will hang out beyond the opposite edge. Total stock 48 by 24, hence 1152 square units. An optional handling specification allows at most 760 square units to move. This is a separate design question. We have no stiffness law. A smaller flap need not be easier to manipulate.

Ash: lower edge to hinge distances at west and east sides are 22/3 and 70/3. Average times 48 gives 736. Birch: along the bottom the moving interval starts at x = −14, along the top at −6. The widths to the right edge are 38 and 30. Average times 24 gives 816. Both flaps exceed half the sheet. Turning the smaller piece instead would lose the marks. Keep the two drawings together even though the guide settings agree.

### Blue card / conventions adopted day 3

One rectangular, uncut, perfectly thin sheet occupies [−24,24] × [−12,12]. The ink points A = (−5,0) and B = (5,0) are labelled. Two horizontal ruled lines on the stationary work surface have ordinates a and b respectively, any real numbers. The rules extend indefinitely, including under and beyond the stock. Registration concerns plan coordinates, irrespective of which face carries the ink afterwards. No other point has a target.

A straight line must cut the interior of the sheet. Hold one side still and turn the other through a half revolution about the line until flat. Require BOTH dots strictly inside the moving half-plane. Overlap and overhang are free. Count a crease by its supporting line, ignoring whether the paper passed above or below the table in the ideal motion. With both dots on one side there is no choice of flap. We study exact positions with no tolerance. No sequences or preliminary folds.

### Scrap H / an objection from day 8

“Both pictures fit the ruler, so why reject Dogwood?” The full-plane mirror carries the left dot down by one and the right dot up by five. For a fixed line the displacements of points on a single open side are all positive multiples of the same directed normal. Opposite nonzero vertical signs therefore force different flaps. Changing horizontal order cannot help. Cedar is more treacherous. Zero vertical travel for one point with nonzero travel for the other means the normal has vertical component and the first point is fixed. It is on the hinge. If the contract allowed a dot on the hinge and required the other to travel, Cedar would work. Requiring only final ordinates while allowing a stationary dot away from the hinge defines a still wider problem.

### Blackboard B / reconstruction, day 5

Write k = (a+b)/2 and d = (b−a)/10. The reflected unit east vector must be (u,d), so u²+d² = 1. This follows by subtracting the endpoint coordinates before and after, and immediately screens excessive separations. The second column is (d,−u): a reflection preserves orthonormality and reverses orientation. Call this linear part R. A translated mirror acts as Rp + v and squares to the identity. Consequently Rv = −v. Its second translation coordinate is k by averaging the two target heights. For u different from −1 the first coordinate must be −dk/(1+u). This solves both equations by the circle identity. A stray horizontal translation would give a glide.

Read the fixed line directly from equality of old and new heights:

    (1+u)y = dx + k.

For this range of u the normal has nonzero vertical component. Indeed with f = dx + k − (1+u)y the entire displacement is f times (−d/(1+u),1). That vector is normal to the displayed line. Adding the displacement changes f to −f, so the midpoint lies on the line. This proves ordinary reflection including for points initially on it. At A and B the values of f are a and b. Equal strict signs identify the moving region. The two possible values of u give different lines whenever distinct and both covered by this formula, since their linear actions differ.

### Envelope C / construction bench, day 6

Given the signed height difference, draw the circle of radius ten about a temporary origin. Intersect with the horizontal at b−a. Each intersection divided by ten supplies the two direction components. Similar triangles give the indicated translation and line intercept using only signed lengths, multiplication and division. Alternatively locate the proposed midpoint image (−dk/(1+u),k), lay off five units either way along the direction from the circle and bisect the connector from A to its proposed image perpendicularly. For strict common signs that connector has positive length. Check B by the displacement identity. At tangency there is only one direction. Elm puts both images on x = −6, ten apart vertically. Fir cannot even supply a direction.

A finite sheet still needs checking. For positive a,b the line rises through the vertical axis at k/(1+u), which can be far above the paper. A drawing clipped at that axis can mislead. On the closed rectangle the linear form (1+u)y−dx ranges from −M to M where M = 12(1+u)+24|d| by independent choice of the two corner coordinates. Thus require |k| strictly less than M. Equality touches only the boundary. This test applies also when d vanishes and u is positive.

### Red slip / correction day 10

For d = 3/5, u = −4/5 the reach M is 84/5. For the other direction it is 36. Set k = 17: the heights 14 and 20 pass the sign test yet only the shallow line cuts stock. At k = 84/5 the steep candidate just touches the upper left corner. At 36 neither works. These trials were omitted from the short table because both guide lines lie outside the sheet. That is permitted. Imposing a landing window would change the counts again. At k = 6 the steep intercept is 30, yet the line crosses both long edges.

### Folded memo / equal guides, day 7

When d vanishes, east remains east under a horizontal crease, or becomes west under a vertical one. Horizontal gives y = k/2 and moves both if k is nonzero and the cut is interior. At k = 0 this line contains both points. For westward images the second translation coordinate has to vanish by the involution equation. Every vertical x = c then gives x' = 2c−x with heights unchanged. Both dots move precisely for c outside the closed interval between them, within the open width of the paper. Hazel records c = 6. A second tracing with c = −8 sends the dots to −11 and −21. Their heights alone cannot identify even which edge went up. For a sequence of unequal settings with k fixed nonzero and d approaching zero the negative root loses reach as M tends to zero. At k = 0 the equal setting cannot be approached along k identically zero by successful unequal trials.

### Ledger legend / copied day 13

The CSV is a selection of exact mirror trials, one candidate per row where available. The first height belongs to A even when its image ends up farther right. Columns after trial_u give x coordinates of the reflected origin, A and B in that order. Terminating decimals are exact. NA means no direction for Fir or an area not tabulated. Inclusion is no certificate of physical admissibility or exhaustiveness. Birch and Ash repeat a single order with different directions. Iris interchanges guide assignments from Ash. Juniper reverses and negates the Birch heights. Kauri and Larch repeat the comparison with horizontal span six instead of eight. The old pencil check for Birch reads “−14 to −22, rise six, length ten.” These are calculations on ideal stock, with no independent measurements.

### Reverse of F / reusable integration rule

For a successful nonvertical line take the lower portion first. At x its depth is 12 + (dx+k)/(1+u) limited below by zero and above by 24. Integrate across the width by splitting at intersections with the two horizontal edges inside the width and summing trapezoids on each affine piece. For zero slope use the constant depth directly. Use the complement if the marks are above. A central inversion exchanges the assignment (a,b) with (−b,−a), retaining u and moving area while swapping lower and upper. A vertical cut moves width 24+|c| through the full height. Under any proposed area ceiling the strict endpoint exclusions for c still apply. An infimum of moving area need not be attainable.
