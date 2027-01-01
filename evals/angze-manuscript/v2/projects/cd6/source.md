# Loose records from the Ash Veil slit simulation

All dates are internal to a fictional numerical study. The object, instrument and observing programme are invented. There are no sky data.

### Drawer K | 18 May | score export

The export has one record per mask, injected shape and fit. Columns after retention are in squared brightness units except example_center_error, which is predicted brightness minus true brightness at zero in ordinary units. fit_variance averages the sampling variance of the fitted value over missing sites. trend_risk and reading_risk are expected mean squared errors against the noiseless curve and withheld detector values respectively. All three are population calculations, rounded to six decimal places at most. The last three columns describe one exposure. The two example MSEs use the entire gap, even when the central residual is small. No square roots taken.

A margin check on the narrow mask at b = 0.003 gives 0.880729 and 0.879084 for the two extreme fits against truth. The difference survived recomputation with rational weights. A slide showing both as 0.88 lost that detail. The half fit gave 0.616843. The plots on that slide no longer exist.

### Card A | 2 May | observing fiction

Imagine a slit across diffuse reflected light behind a bright foreground star. A reduction pipeline masks a central section to avoid stellar contamination. We can simulate an uncontaminated exposure first and hide entries afterwards. We want predictions of the readings that would have been recorded without the star. A separate interest is the diffuse component itself. No star flux is added anywhere. Wider exclusion is intended to mimic more cautious reduction. The mask is fixed before drawing the measurement errors.

Take thirteen point samples one arcsecond apart, x the signed numerical offset in arcseconds from the star, all integers from −6 through 6. Brightness is in arbitrary linear surface brightness units. Set

m(x) = 80 + 0.8x − 0.6x² + 0.02x³ + b x⁴.

Use b in {0, 0.002, 0.003, 0.010}. These are stress settings for departures from a local cubic. The last can turn the profile up towards an edge. Nothing constrains a fit to be monotone or mirror symmetric. Each measurement adds an independent fair sign times one unit. A new exposure redraws all thirteen signs. This simple readout model omits photon statistics and any averaging across a pixel.

### Slip H | 20 May | electronics question

Could a common error on the two surviving samples nearest the mask matter? For a proposed rerun at g = 2 and b = 0.003, add the same independent zero-mean deviate of standard deviation 0.5 to those two training readings only, keeping their original noise. Leave hidden readings alone and freeze the original fits' weighting rules. No rerun was made. A unit injection on that pair in a blank input produced the following outputs in order from x = −2 through 0. Reflect to obtain the other side.

* Zero retention gave 0.78484, 0.87653, 0.90709.
* Half gave 1.18708, 1.47715, 1.58040.
* Full gave 1.58931, 2.07778, 2.25370.

These are simultaneous injections. The electronics idea came after scoring. A different fault under discussion adds one random pedestal to every site of an exposure, including the withheld sites. A flat input of seven returned seven throughout for all six operators.

### Book C | 4 May | frozen procedure

Hide every site with |x| ≤ g for g equal to 1 or 2. Call the remaining sites T and the hidden set H. Give each member of H equal weight within its mask. Compare ordinary least squares with intercept through degree three and through degree four, plus the arithmetic midpoint of their predicted values at each site. Retention a is the fraction of the difference from cubic towards quartic. Do not choose a using the hidden data. Shape labels are available for scoring only. Compare methods on identical readings. The principal loss is mean squared error predicting the missing readings over repeated independent exposures at a fixed shape and mask. There is no frequency distribution over shapes.

### Envelope F | sealed 5 May, opened 17 May

Before any scores were generated we predicted that the midpoint would beat both pure fits on principal loss at b = 0.002 for each mask. We expected partial suppression of a noisy correction to help with a modest departure, and suspected the benefit would grow with the gap because the quartic would have less support. We made no forecast of the best method for the other shapes. The two gap sizes and all four injections were already on the run sheet.

### Paper tape J | 16 May | replay

The illustrative exposure uses the following fixed errors in increasing x order, copied from a hand-selected sign card to make independent implementations comparable.

+1 −1 −1 +1 +1 −1 +1 −1 −1 +1 −1 +1 +1

Reuse the card across all shapes and masks. This is one admissible pattern. It has no privileged status in calculating expectations. For b = 0.002 with three sites withheld, the hidden errors read −1, +1, −1. At the wider mask the full fit's central error stayed at +3.333437 throughout the shape sweep. At b = 0.010 there the midpoint's example reading MSE was 1.127219. A lab message calling this the “best high curvature predictor” omitted the card identifier.

### Ledger D | 11 May | implementation

Store polynomials as values on the entire grid. Starting with powers zero through four in order, subtract from each power its projections on all earlier orthogonalised columns. Every inner product sums products over T only. Evaluate each subtraction on the whole grid. Retain monic scaling. Denote the resulting columns by p_j and their training sums of squares by D_j. Each output at h uses a row of weights indexed by training site t. Sum p_j(h)p_j(t)/D_j for j from zero through three and add a times the corresponding fourth term. Multiply by the training vector. For independent unit errors sum squared weights within each row for variance. Apply that row to the noiseless training inputs and subtract m(h) for bias. Average squared biases plus variances over H. For the reading score include the withheld noise in the expectation. An alternative check loops over all 8192 equiprobable sign cards, scoring before averaging. The export used row arithmetic.

### Back of D | 12 May | checks on scale

With q = p_4 the narrow calculation gave q(0) = 145704/545 and D_4 = 60745152/545. For the wider gap these became 168138/409 and 20903184/409. The estimated monic fourth coefficient in the full fit has standard deviation 0.00299531 or 0.00442339 respectively. Fitting a pure x⁴ input by the cubic left input minus prediction equal to q. Changing the linear term from 0.8 to −1.6 left all residuals unchanged when the truth and measurements were changed together.

### Memo R | 22 May | where the simulation stops

One colleague proposed checking only whether residuals outside the gap look random before transferring the result to an unknown cloud. Consider a second sky obtained by adding a smooth knot of height four to the original profile. For |x| < 1 use 4 exp(1 − 1/(1 − x²)) and elsewhere use zero. Every derivative joins at the ends. Even the narrow run has no training sample inside this knot. An independent uncontaminated central measurement would distinguish the two proposed means with the stipulated bounded errors. Actual optical blurring could spread such a feature into neighbouring samples. No blur kernel or minimum spatial scale was specified.

### Strip S | 19 May | diagnostic injections

At g = 1 perturb both outermost training values by +1. Central predictions shift by −0.29541, −0.00985 and +0.27571 in increasing retention order. Perturb every positive training coordinate's brightness by +1 instead and all methods shift by 0.30728, 0.50000 and 0.69272 across the three hidden positions. In this test negative coordinates were untouched. The technician initially suspected a stale output buffer because the second triplet repeated. The test was repeated with reversed coordinate order and gave the same physical predictions. These exercises used no random noise and were never pooled with the score export.
