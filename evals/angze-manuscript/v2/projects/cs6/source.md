# Loose records from the Paper Kite vector workshop

All names, scenes and logs here belong to a constructed computational study. Dates are session labels. The project simulates a stroke processor on prescribed animation poses. No external renderer or production footage entered the study.

## J / 18 May / marginalia on a printout

Silk and Wire look alike when you look only at the counters for requests. I deliberately gave each thirty-two high arches and thirty-two low ones and changed which set flexed. In Silk the high ones travel intact. In Wire those are the ones that bend. The motion of every anchor is otherwise inherited from Loft, with the extra horizontal displacement on the final control of a flexing stroke. No early exits here. The two names on the printout were assigned after the run. Both clips were designed after we saw Low. Neither belongs in the sealed forecast.

Per transition the clean pass sees 32 times 15 plus 32 times 3, or 576 nodes in either scene. Wire revisits 480 of those and Silk revisits 96. In both cases the gate inspects 256 controls. If anyone asks whether those two have different amounts of detail overall, they have exactly the same distribution of subdivision depths at every pose.

## B / design sheet, 8 May / geometry

Sixty-four separate open cubic Bézier strokes, indexed i from 0 through 63. There are eleven poses numbered t = 0 through 10. No interpolation between poses is queried. At rest take the four ordered controls

    (0,0) (12,h) (24,h) (36,0)

and add (48 times (i mod 8), 96 times floor(i/8)) to each. Height h is either 64 (high) or 4 (low). For pose t add (3t,2t) everywhere, then, on designated flexing strokes only, add (t mod 2,0) to one specified control. Count controls from zero. All coordinates are in drawing units. Thus even a flexing stroke returns to its original shape at even poses. A stored entry describes only the last pose of that identity. Looking further back would be a different simulation.

Loft uses high arches with indices 0 through 15 flexing at control 3. Nib substitutes control 1 for control 3. Low repeats Loft at low height. Fold puts all 64 high arches into the Loft flexing mode. For both later mixed runs indices below 32 are high. A pencilled amendment here refers to J for their motion.

## F / sealed prediction, signed 10 May before running the paired passes

Today's pilot was one isolated unperturbed high arch. It visited fifteen nodes, leaves included. For Loft I expect the horizontal nudge to leave that count alone. Each of the ten transitions should save 48 full traversals at a charge of 64 times four control tests. Against 9600 units for fresh processing I predict 4960 with reuse, a reduction of 4640 units, about 48.3 percent. This is a forecast for the equal-charge accounting rule on the warm part of Loft only. No elapsed time prediction. I have written no numerical prediction for the other scenes.

## D / kernel card, supersedes the preliminary sketch

For an ordered control list Q inspect both consecutive second differences Q[j] − 2Q[j+1] + Q[j+2], j = 0,1. Stop when the largest absolute component across both vectors is at most one. Each invocation costs one node visit, whether it stops or splits. To split, average adjacent controls, repeat on the three results and again on the two results. Use the left and right edges of this averaging triangle as child cubics in path order, meeting at the final average. Visit left before right. Emit the initial point once and append the last control of each terminal piece. Use exact dyadic arithmetic throughout. There is no claim that the stopping rule measures a particular perceptual error.

Audit from 17 May. Both vertical differences are −h. For parent differences A and B, the halves have differences (A/4,(A+B)/8) and ((A+B)/8,B/4), by expanding the averages. The largest possible horizontal magnitude at the root is two for Nib and one for the other flexes. The vertical component dominates even on Low. After d levels the maximum is h divided by 4 to the power d. The inclusive test matters at the last level. Depths three and one give eight and two leaves respectively. The complete binary traversals therefore visit fifteen and three nodes. No pruning by viewport or stroke width.

## H / what went into the export, 19 May

For each clip build a separate initial entry for every stroke from a fresh traversal at zero. Reset counters. On each subsequent pose process in increasing index order. The reference pass always flattens the current controls from scratch. The experimental pass computes displacement of control zero from its previous position, charging one control test for this seed. Compare the other displacements with that vector in index order, charging one test each through the first disagreement. On disagreement discard the old list and flatten from scratch. Otherwise shift all cached vertices by the seed. Save current controls and resulting list in either case. No sharing between strokes. Compare ordered output lists exactly per stroke per pose, including length. A mismatch counts once regardless of how many coordinates differ.

The comma file is the final counter export. Hits and misses count stroke transitions. Rebuilt nodes are all node visits on misses. Scores sum visits and tests at one unit apiece. There are no tests in the fresh pass. Output movement, storage, lookup, comparison of completed outputs and initialization are outside both scores. We did not instrument wall time, bytes moved, allocation or display hardware. Even the cold traversal common to both passes does not tell us what it costs to establish the storage.

## C / notebook fragment, 12 May

Loft export checked against seal. Zero unequal lists over 640 comparisons. The residual 2400 visits are exactly sixteen complete high traversals per transition. Nib finished with the same residual and 320 fewer tests. At first I thought the nudge made a flatter curve. The visit counts rule that out as an explanation of the score difference. A failure at the second control saves two inspections per miss. Neither version skips writing vertices.

## G / bug discussion, 15 May

Low passed all comparisons yet spent 1120 units more than fresh. Fold also passed and added 2560. A good agreement check tells us little about useful savings. The equality of displacements certifies that averages translate and second differences are invariant. Apply that argument down both children and the whole ordered list translates. Failure of the check only withdraws the certificate. It need not change subdivision depth. In fact these runs never change it for a given identity. Recycling just the split pattern could be interesting, but we did not implement it.

## K / accounting discussion, 20 May

If one control inspection were charged c node equivalents instead, the avoided visits would have to exceed c times the test count for a strict saving. Loft would tie at 7200/2560 = 2.8125. A plausible implementation could still spend most of its time shifting long lists or chasing pointers. We have no calibration. Repetition of the identical deterministic run gives no sampling distribution for artists' clips. The six settings are controlled examples, with no frequency weights. Exact translations in dyadic coordinates are convenient. Floating equality under transformations, edits that reorder identities, and histories longer than one pose have not been tested.
