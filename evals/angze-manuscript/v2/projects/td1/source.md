# Exchange notebook

All material is synthetic. The district names are local to the calculation. Units are crates per shift and integer fee points.

## R7. Inspection sheet

A van may carry crates against the numbered direction. Record that as negative flow. A zero entry incurs zero charge. The finance sheet bills each lane separately, including the return lane. The district file data.csv is Table 1. The gate rating on the Lake row is the sole exception to the numerical ratings in the file. Use the permit below wherever the Lake cell reads PERMIT. No residual demand or congestion model is available. Two clerks independently signed off on the six source entries, one saying “four dispatched from the first depot” and the other “net four from Hill”. This is the same datum.

## P. Permit in force

The Lake lane can carry at most four crates in either direction. The permit applies throughout the ordinary worked example. Separately consider an emergency closure setting the Lake rating to zero with every other rating unchanged. The expansion proposal concerns ordinary ratings and raises all six by one, including Lake. Neither proposal is cumulative.

## R4. Request from operations

Management asks whether cutting the return lane and solving the resulting chain is harmless when the overall net supply is zero. A second proposal minimizes the busiest lane's absolute load. An inspector instead cares about the largest common integer number of crates by which every lane could simultaneously be derated while retaining the possibility of some balanced dispatch. Evaluate these distinct criteria on the ordinary district. Report the greatest derating achievable by a minimum-fee plan too. The operator can reroute after a change, and a lane may be derated to zero, never below. Fees are the primary objective on the original district. Distinguish a choice among ties from uniqueness.

## R2. Design specification

Number n depots cyclically from 1 through n, with n at least three. Lane i joins depot i to the next, lane n returns to 1. A crate is indivisible. Net outflow at depot i must equal b_i, a signed integer. For each lane the signed integer flow x_i has |x_i| at most its nonnegative integer rating c_i. Its fee is w_i |x_i| with positive integer w_i. Minimize total fee over all admissible dispatches. Model a single static balance. Nothing restricts intermediate handling, forbids transshipment or prices inventory. A plan is its signed lane vector, without route labels. The mathematical question includes arbitrary data, even unbalanced supplies. The district CSV columns, in order, give the depot, its supply, its outgoing lane rating and its fee rate.

## R1. Pencil derivation

Call the return flow z. Cumulative net supply through depot i is S_i, with S_0 zero. Repeated substitution gives x_i = z + S_i. Closing the last lane requires S_n zero. Conversely these assignments meet every node equation when balanced. For each lane z lies in the closed integer interval centred at a_i = -S_i with radius c_i. Intersect them by retaining the greatest lower endpoint L and the least upper endpoint U. An empty intersection has a short witness from the two extremal lanes. Their centres differ by more than the sum of their ratings. On the cyclic block between their cuts the net imbalance would have to cross those two lanes. If both endpoints coincide exactly, the single z works. The number of possible plans when balanced is max(0,U-L+1).

## R6. Cost worksheet

Write F as a sum of weighted distances to a_i. For an integer step from t to t+1 every centre through t contributes its weight positively and every later one negatively. Thus the increment equals twice the cumulative weight through t minus the total. A colleague broke ties by taking the first centre where the running weight reaches half. Another took the first where it strictly exceeds half. Between their picks the charge is flat if they differ. Combine coincident centres before testing. For a constrained answer project both picks onto the feasible interval. Check that no omitted integer ties survive outside the resulting span. A one-sided check suffices at either feasible boundary, and no neighbour check is needed for a singleton. Sorting n centres and summing weights takes O(n log n) comparisons and O(n) stored records in a unit-cost arithmetic model. Once a candidate and its neighbours are supplied, the sign test and balance checks can instead be performed by linear scans. Do not assume small fees, expand weights into repeated observations or count bit operations with this estimate.

## R3. Headroom worksheet

For a common derating d replace every c_i by c_i-d. Algebra gives endpoints L+d and U-d. The width U-L cannot exceed twice any individual rating. For a fixed feasible t the minimum remaining slack is the smaller distance to the two bounding endpoints. Include the whole set of plans attaining the best headroom, and specify how to break ties for headroom within the cheapest interval. Minimizing the peak absolute flow, if requested, amounts to minimizing the maximum distance to the two extreme centres, subject to feasibility. Equal ratings would make headroom and peak load equivalent. There is no guarantee of equal ratings here.

## R8. District scratch work

The running totals in file order are 4, 3, -2, 1, 2, 0. The running fee weights in ascending centre order are 3, 4, 5, 7, 9, 10. These checks are independent of the permit. One provisional bid returned no crates along lane six (z=0), so it never used that lane. Its submitter verified balances but left the ratings unchecked. Another planner says an extra unit on every lane always cuts the optimum fee. No general proof was offered. For the audit give ordinary endpoints, the signed vectors of all fee minimizers and their costs, then recompute the feasible and cheapest intervals and minimum fees when applicable under the two independent proposals. Use integer arithmetic and identify which lanes witness any impossibility.
