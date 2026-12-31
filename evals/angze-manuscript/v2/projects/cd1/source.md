# Point counter dossier

These are synthetic records. Machine Finch, the procedure and all measurements are fictional. Use the recorded numbers without inferring a distribution of timing errors.

## T. Timing export

The protected file data.csv gives Table 1. Each cloud contains 10,000 labelled integer points. Columns after the name give occupied cells for the default grid, exact distance tests by the grid, hits from the reference, and three separate median wall times in milliseconds. The three timers concern a direct all-pairs loop, the complete grid method and a deliberately wasteful comparison called Replay. Times are medians of seven individual complete calls per combination. Run order within each of seven blocks was permuted. No paired times or dispersion survived the export. Finch ran one CPU thread. The same executable, compiler settings, accumulator and final comparison kernel were used throughout. Inputs were resident and in generator order. Elapsed time starts before any auxiliary structures are allocated and ends after their release. Cloud generation, loading and correctness exports are outside every timing. The untimed first call warmed each path; no index persists. Every path returns the number of unordered hits. Across all seven timed calls per path the hit totals agreed with the reference. Audit builds also exported the sorted lists of hit label pairs once per cloud per path. Those lists agreed exactly. All pair and timer columns refer to origin (0,0).

## N. Prior note filed before measurements

The expensive inner work comprises testing squared distances, even for pairs whose coordinates cannot be close. The direct reference takes n(n−1)/2 tests regardless of the data. The proposed grid should win when its candidate fraction is below two percent and the accumulator agrees with the reference. The two-percent cutoff is a forecast for the four Finch examples, inferred from an informal cost budget, never an observed transition. If a cloud falls wholly into a single cell there is no pair work to save, and indexing may then cost more than it saves. A rival proposal attributed any speedup to reordering point records for better locality. A second suggested ignoring neighbouring cells to reduce lookups.

## G. Generator slips

All loops begin at zero. Generate labels in lexicographic loop order (i, j, k), with any absent k omitted. Every loop bound is exclusive.

- Plain uses i,j < 100 and the point (4i+1,4j+1). The horizontal and vertical nearest neighbours are just at the cutoff. Diagonals are beyond it.
- Twin uses i < 100, j < 50 and k < 2. Point coordinates are (16i+3+2k,16j+1). The closest pair in each motif straddles a vertical grid boundary. Different motifs are too far apart to be candidates.
- Islands uses i,j < 10 and k < 100. Coordinates are (8i+1,8j+1) for every k. Distinct sites lie two cells apart along at least one axis. Labels at identical coordinates remain distinct.
- Knot uses i,j < 100 with every point at (1,1). The coincidence is intentional. The generator has no measurement noise.

## B. Code walk

Input is a finite labelled list of points in the plane. Count each pair of distinct labels once when its squared Euclidean separation is at most 16. A coincident pair counts. Use exact integer arithmetic with sufficient range for differences, products and totals. No periodic boundary, self-pairs or floating tolerances. The direct reference visits labels in input order with second label larger. At grid origin (a,b) assign the cell (floor((x-a)/4),floor((y-b)/4)). Cells are left and bottom inclusive, and top and right exclusive. Cells are unbounded in both directions. Implementation sorts records by cell coordinates then label, builds a compact directory of distinct cell keys and the associated contiguous runs, and uses binary search to find a key. With the ordinary lexicographic order on keys (x before y), visit pairs within each run by increasing positions. Then look up the four offsets (0,1), (1,-1), (1,0), (1,1) and take the Cartesian product of the current run with every present target. Even an empty lookup is counted as an attempt. Every proposed pair uses the same final squared-distance test. All counters use exact arithmetic here. The production call retains no hit list.

## C. Replay implementation

Replay builds the identical sorted point array and directory, then runs the full upper triangle over sorted positions, without neighbourhood lookups. The same final test runs on every pair. Keep the distinction between pruning plus its iteration pattern and pure unit cost per distance test. Replay controls for sorting, record order and directory construction. It does not keep the sequence of memory accesses during enumeration fixed. Compilation was shared. No cache or bandwidth counters were collected. Direct and Replay differ in both order and setup. Knot uses one grid run, so all three execute the full number of tests.

## D. Geometry page

If two cell indices along one coordinate differ by at least two, separation in that coordinate exceeds four. This follows from the open upper edge of the earlier cell. Thus the candidate stencil cannot lose a hit even at equality. Exactly one of the two orientations of a nonzero adjacent offset lies in the four-entry list. A coarser bounding square still admits distant diagonals, requiring the final test. In any run of size m there are m(m−1)/2 internal candidates. Add products of run sizes for each selected neighbouring pair of cells. For M occupied cells the implementation uses 4M lookup attempts, O(n log n) sorting, O(M log(M+1)) lookup work and O(C) candidate tests for C candidate pairs, with O(n+M) working words under the fixed-size arithmetic model. Include linear scans of records and directory overhead in the bound. C can grow quadratically. A cap s on run size gives at most n(s−1)/2 internal candidates and 4ns cross-run candidates. Bounding the average run size alone need not bound the largest run.

## V. Untimed verification slips

Within-cell enumeration alone gave 0 on Twin at the default origin. Moving just a from 0 to 2 grouped each Twin motif into one cell, changing occupied cells from 10,000 to 5,000. The complete grid still tested 5,000 pairs and all passed. Within-cell enumeration alone also found 5,000 after the move. No shifted timings exist. Include the floor-division unit check on (-1,0), (3,0), (4,0) in that order at the default origin. Cell first indices must be -1, 0 and 1. The first and second form a hit at distance four and the second and third at distance one. The outer pair is too far apart. Truncation of -1/4 toward zero would give a different directory. This check concerns cell membership as well as output. No failure rate for other implementations can be inferred.

## A. Studio diary

The display palette was revised. The old plot legends were archived. A spelling change was made to the internal slide title. None affected the executable. A duplicate operator note reads “Knot is a full triangle on every path”. It describes the timed Knot record, not a replication.

## M. Reviewer memo

Compare both direct and Replay against the complete grid, state the ratio convention and calculate the predicted fractions using exact counts. Establish why Plain can incur rejected tests. Treat the complete process time as the decision metric. A customer knows only the number of points in a new image and asks whether that suffices to predict a win. No test of repeated queries on a reused directory, other hardware, non-integer inputs, other radii, performance at larger n or alternative grid widths is on file.
