# Bench archive | The two ends of a magnetic carriage

## G — Loose page from the reduction book, last afternoon

Somebody has put "twenty microns of travel" on the cover. That's the right end. In order of build number I get 20, 20, 20, 21, 19, 22 for the test right end after reversal. The left gives 4, 2, 6, 3, 3, 4. Check against the export before using. The centre series is 12, 11, 13, 12, 11, 13 micrometres. Arithmetic mean 12, sum of squared departures 4 square micrometres, ordinary sample SD sqrt(4/5) = 0.894 micrometres. Across the same six builds the couple centres are 0, 1, −1, 0, 0, 0. The paired differences are 12, 10, 14, 12, 11, 13. Sum of squares about 12 is 10. Sample SD 1.414, standard error of mean difference 0.577, both in micrometres. Descriptive repeatability across assemblies only. These errors don't cover a common calibration fault.

## B — Drawing legend, before assembly

Horizontal rigid bridge along x, two parallel leaf supports symmetric about x = 0. Our centre is the midpoint of two polished flags at x = ±30 mm. Readers fixed to the bench look along y and report increasing displacement toward the operator on both sides. No mirror sign change on the left. Positive yaw about vertical z brings the right end forward. At small angles flag travels are T minus Y on the left and T plus Y on the right, where Y is 30 mm times the yaw in radians. Even 12 micrometres of Y is only 0.0004 radian. End difference divided by two gives edge motion, not an angle. Optical readings are relative to arbitrary electronic origins.

A removable board is fixed on the bridge. External pole shoes stay on the base. Vertical field through the board, horizontal printed conductors, flexible supply loops. At positive field (+z) and positive current the test trace runs toward negative x under the right shoe, so its local magnetic force should point toward positive y. Its return runs outside the nominal gap. No survey of fringe field. The board, clips and compliant parts of the leads all move. A net load is the resultant transmitted to the suspended system. An isolated closed circuit in perfectly uniform field has zero net magnetic force since the vector line elements sum to zero. Don't apply that argument to the entire bench.

## J — Metrology envelope, filed separately

Before each run both readers traversed against a common displacement reference. After scale adjustment each residual fractional gain error e is bounded in magnitude by 0.02 over the used range. Treat errors as fixed within a run, possibly opposite and shared across builds. Actual indicated travel before final digitization is (1+e) times true travel plus a constant. Table entries rounded once to nearest micrometre. No retained subdigit readings. Rounding can contribute at most 0.5 micrometre to a single reader's four-state contrast because absolute coefficients sum to one. No assumption about noise distribution for this calculation.

For a pure rotation the unrounded indicated centre is (eR−eL)Y/2 and the indicated half-difference is [1+(eR+eL)/2]Y. Thus even allowing for rounding one may bound the apparent centre by 0.5 + 0.02 times (absolute observed half-difference + 0.5) divided by 0.98, all lengths in micrometres. This tests rotation about the specified centre only. For mixed motion one may instead invert each scale separately, allowing for rounding before division. For signed values consider both endpoints. That's useful for individual builds. No simultaneous guarantee against creep or changing zero.

## D — Switch log, collection days

Six independently cut pairs of leaves, each fitted to its own bridge and separately printed board. Used the same jig, supply, pole assembly and two readers. No discarded builds. Each assembly was seated once. Test selected the offset winding. Couple selected a second circuit on the same board with opposite active runs in the two gaps at equal distances from the centre. Both gaps have the same nominal field direction. Equal opposing forces would turn the bridge with no resultant. Trace lengths chosen in a pilot to give comparable angular motion. The two circuits have different returns. This is an intended couple, not a calibrated torque standard.

Each selection used both field polarities at the same coil drive magnitude and both board current signs at 0.40 A magnitude. One settled reading per end per state after 15 s. First sign in headings is field, second board current, p positive and m negative. Columns sorted for export. Odd builds used pp, pm, mm, mp and test first. Even builds reversed both the state sequence and the order of selections. No continuous readings or zero checks between states. Circuit switching did not require handling the bridge.

## A — Proposal fragment

Can an offset winding pull the carriage bodily, or could the familiar swing of its right flag be entirely a turn? A couple made by two magnetic forces reverses with current just as a single force would. Reverse field as well and the ambiguity survives. A second flag seemed cheaper than measuring field everywhere. Pilot with the old single reader was only for choosing geometry. Never pool it.

## H — Static checks copied from cards

Central horizontal reference loads of ±0.20 and ±0.30 mN applied with a calibrated spring probe before energising. Nominal translational stiffness 20 N/m, observed effective range 19 to 21 N/m across all builds, including calibration allowance. Centre returned within 1 micrometre of starting zero on unloading. No separate stiffness assigned to each export row. Use nominal stiffness for scale only, assuming linear static response and negligible translation due to applied moment. With that convention 1 micrometre corresponds to 0.020 mN. Even a real couple can move the midpoint if the elastic centre is displaced. The couple circuit checks that possibility at comparable rotations but unknown residual thrust could conceal coupling. No independent pure moment calibration. The stiffness range alone doesn't bound all sources of force error.

## E — Back of switch log

For each reader take (pp − pm − mp + mm)/4. Products of the two signs are +, −, −, + in that order. This extracts the part odd in both drives, cancelling a stable baseline and effects of either sign alone. With a perfectly reproducible four-state response it works without a linear field law. A drift correlated with the sequence or a mechanical pull on current leads in the reversing fringe field can survive. A constant thermal expansion at fixed current magnitude drops out. Reversing order between builds is a precaution, not a drift measurement.

## K — Second reader's margin

I checked the couple rows from the exported integers. Left contrasts −10, −8, −12, −10, −9, −11. Right 10, 10, 10, 10, 9, 11. Half-differences 10, 9, 11, 10, 9, 11 versus test 8, 9, 7, 9, 8, 9. Similar scale, no exact matching except build 2. In that build the two right readings after reduction are 20 and 10. Compare the left signs too. A right-only comparison would give a positive signal even in every nominal couple run.

## F — Closeout discussion

No locations along either return were instrumented. Even if force and moment were known exactly, extra transverse loads in proportions +1, −2, +1 at three equally spaced x positions leave both totals unchanged. No inference of a local force density from these readings. A future check could reroute only the moving leads while holding the active trace and field fixed. An independent applied moment of known zero resultant would test the suspension more directly. Neither check was done.
