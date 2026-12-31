# Rebinning records

Synthetic data from the fictional Firth console. No field measurements.

## K. Audit drawing

Source cells [0,4) and [4,8) have densities 1 and 5. Target boundaries are 0,3,6,8. Expected target masses 3,11,10. Densities follow by division by 3,3,2. The total is 24. The illustrative faulty vector 4,10,10 would have the same total. No tested implementation produced the faulty vector. A midpoint shortcut taking the value at each target midpoint times target width would give 3,15,10. The question concerns a piecewise constant source description on a line. It cannot establish accuracy relative to an unknown smooth physical field.

## W. Timing log

Table 1 in data.csv reports timings in microseconds. Each entry is the median of eleven elapsed times, each measuring a block of 100 consecutive calls and dividing by 100. Each path had one untimed warm-up block. Execution on one Firth CPU core, fixed executable, each input resident. Within a measurement block requests are reused but no index, permutation, cursor or output survives a call. The driver interleaved the paths in rotating order across blocks. No raw spread or power data remain. Each complete timed call starts with the supplied interval records and preallocated destination slots and ends with masses written in the supplied order. Temporary allocation, sorting, position tracking and restoration when needed are included. Input generation, validation and the external correctness oracle are excluded for both methods. Inputs were guaranteed valid. The diagnostic column is a different contract. A batch already placed in coordinate order outside timing is processed by the streaming kernel into coordinate order with no restoration. A dash means no extra diagnostic was needed. No measured breakdown of preparation versus restoration.

## A. Implementations

On both sides the source list is already in spatial order. All intervals have positive integer length, are half open, and partition the same finite domain without overlaps or gaps. Each target record carries its original slot. The caller declares whether the target list is ordered. The independent method can process any order. For each target it binary searches a general array of source right edges for the first one strictly greater than its left endpoint, then walks forward through intersecting cells. It does not use the uniform test spacing. The streaming method needs coordinate order. On unordered requests it sorts a temporary copy by left endpoint, fills a temporary result in that order and scatters it back by original slot. On ordered requests it writes directly. The ordered kernel keeps the source cursor across consecutive targets. Both methods use exactly the same integer overlap routine and a wide exact accumulator. At equal right edges finish both intervals, never counting a zero-width overlap. At a target edge inside a cell that source cell is still needed. At a source edge inside a target only the source advances.

## L. Prior engineering note

Filed before measurement. Repeated searches for the start of each target could dominate when there are many small ordered targets. Expect an ordered advantage in each large batch, a smaller relative gain for eight long bins, and a possible reversal for a scrambled batch if preparing ordered input is expensive. A competing account says fewer overlap multiplications explain any gain. Exact positive overlap counts were gathered in separate instrumented calls for each path. No instruction, branch, cache or binary-search-only timers exist.

## G. Request construction

The timed source has 8192 cells of width 4 starting at zero. Density of cell i, starting at zero, is 1+(i mod 4). End of domain 32768. Full mass 81920. Eight partitions it into eight equal intervals. Aligned uses width 32. Offset has internal cuts 1+32j for j=0,...,1023 with both domain endpoints included. Zigzag takes exactly the Offset intervals in input positions k=0,...,1024 from spatial ranks 2k modulo 1025 (zero-based). Fine uses width 1. Only Zigzag arrives unordered. For the diagnostic the spatially ordered Zigzag input is identical to Offset. The separate timing series happened to give equal medians. Data columns are name, target count, shared internal cuts, positive overlaps per path, independent time, complete streaming time and diagnostic time.

## V. Validation page

For every supplied target [l,r), subtract the value at l from the value at r of an independently coded cumulative mass formula. For integer x from 0 to 32768, let a=floor(x/16), u=x−16a, b=floor(u/4), v=u−4b. The formula is 40a + 2b(b+1) + (b+1)v. Compare in caller order. Both paths matched every target and the full mass on each workload in separate validation calls. Checks used exact integers. Positive overlap counts equal the number of elementary intervals in the union of the two ordered cuts, n+m−1 minus the number of shared internal cuts for n sources and m targets. The count has no dependence on list order. The general geometric argument applies to arbitrary partitions under the assumptions in A. Only the periodic source above has an oracle on file for the timing study.

## F. Notebook fragments

The console log first lists Fine, then the two offset batches, then Eight and Aligned. A note in a second folder says “Same 9216 overlaps at both orders”. This refers to the same instrumentation. Unordered data without permission to buffer, interpolation accuracy, floating sums, alternate devices, guaranteed crossover points and amortised sorting over repeated requests are outside this series.
