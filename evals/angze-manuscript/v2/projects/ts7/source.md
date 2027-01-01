# Flag cabinet | loose leaves in filing order

### J7 — returns ledger, 21 May

Here is the awkward tray. Nine columns and nine ordinates, all read modulo nine. We laid out the complete ordinary rows 0, 1 and 3. Every red label is used three times. Every blue label hangs on nine displays. Total memberships look perfect. Yet the horizontal display with intercept zero misses the slope-three display with intercept one altogether. Change that intercept to zero and they meet at abscissae 0, 3 and 6. Of the 81 comparisons between those rows, 27 have three meetings and 54 have none. Differences one and two elsewhere are harmless. The 108 within-row pairs and 162 remaining cross-row pairs are good. This accounts for all 351 pairs in F. The tray stays in the ledger because it caught a bad shortcut in the proof.

### B2 — definition card, 4 May, amended 6 May

A flag has an identity and a permanent colour, red or blue. Copies of the same identity can appear in several displays. A display is a set containing one blue identity and r distinct red identities. Pools are finite but can be chosen as large as needed. Count only used identities. Fix integers r at least two and a at least two. A red flag may occur on at most a displays. No such ceiling is specified for blue. Require at least two different blue identities in the collection. Every two different displays must have exactly one identity in common, of either colour. Maximise the number N of displays. Blue groups are the classes with identical blue flag. Earlier slips saying “one colour in common” are void. Matching colours without matching labels would count both colours every time.

### H4 — note on the two small trays, 19 May

D and E have six displays numbered 1 through 6, four red places each, allowance two. D puts 123 together and 456 together. E puts 12, 34 and 56 in separate groups. Give each group its own blue flag. For every unordered pair in different groups issue a fresh red identity to its two ends alone. Top up each display separately to four reds with new private flags. D needs nine shared red identities and six private ones. E needs twelve shared identities and none private. D has six within-group pairs and E has three. Together with the cross pairs both total fifteen good comparisons. Group sizes cannot be changed by permuting labels. These trays were chosen by hand. They say nothing about how many types exist at the maximum.

### K1 — blackboard copy, 23 May

Fix a display U in a blue group of size g. Its g minus one companions use up their permitted intersection with U on blue. No other display can use its blue flag. Consequently the sets of other holders of the r red flags of U are disjoint and partition the N minus g outsiders. With m(f) the total number holding red f,

$$
N-g=\sum_{f\in U,\ f\ red}(m(f)-1)\le r(a-1).
$$

Separately g cannot exceed r (see C5). Adding gives N at most ra. This is a local estimate at an arbitrary U. At equality neither step can lose even one unit anywhere. Every group has r members and every used red occurs a times. Hence precisely a groups. A red occurs at most once per group so now occurs once in each. There are r squared red identities by counting the r reds at each member of one group. Each group partitions this same stock into r sets of size r. Sets from different partitions intersect in exactly one point. Conversely any a such partitions yield equality by attaching group blues. No assertion that the partitions admit coordinates.

### C5 — demonstration script, 9 May

Put all displays carrying one particular blue flag face up. Their red sets are disjoint because a second shared flag is forbidden. Take a display with a different blue flag. Place a paper clip on each of its red flags as it finds a match in the face-up group. No clip can do duty twice and every face-up display needs a clip. This works even for a group of one. If we remove the second-blue requirement, we can keep adding displays with one common blue and entirely fresh reds. The supply is finite in each example but there is no uniform limit.

### M3 — margin of partition sketch, 26 May

Through a fixed red point at equality there is one block in each partition. The other r minus one points in these blocks must be distinct across partitions. Thus a(r−1) ≤ r²−1, or a ≤ r+1. At this endpoint every other point occurs exactly once alongside the chosen one. Above it the bound still holds but cannot be attained. We did not determine the best smaller value. Distinguish this general obstruction from the smaller limit of some coordinate recipes.

### A9 — drawing instructions, 7 May

For prime r take red identities (x,y) in the square of residues modulo r. Ordinary row s consists of r displays, one per intercept b, each using the graph y = sx + b and blue label B_s. Add a possible row V with displays x = b and a separate blue. Choose any a rows from these r + 1. Each row partitions the square because each point supplies its own intercept. Distinct slopes give one common point by division by a nonzero residue in a prime field. A vertical meets a graph at the ordinate obtained by substitution. Thus ra displays work throughout 2 ≤ a ≤ r+1, including r = 2 where all three rows give six displays with four red labels. P uses three ordinary rows at five, V in the case column denotes the full six rows at five. Pair totals are 15 times 14 over two and 30 times 29 over two.

### L8 — arithmetic addendum, 25 May

For composite r the full ordinary rows s,t require solving (s−t)x = c−b modulo r. Put d = gcd(s−t,r). A right side divisible by d gives one solution modulo r/d after division, hence d solutions modulo r. Other right sides give none. Equal intercepts expose any nonunit. With all intercepts present the exact criterion is pairwise unit differences. If p is the least prime factor of r, at most p ordinary slopes survive reduction modulo p without collision. Slopes 0 through p−1 attain this since no positive difference reaches any prime divisor. One vertical row can always be added. This conditional result only describes the modular recipe. C replaces slope three in F by two. Same sizes, same usage counts, all 351 comparisons pass. With d greater than one, r²/d pairs between the offending rows are multiple. The rest miss.

### G6 — sorting slip, 16 May

A total of shared incidences can conceal compensation. In F the 27 triple overlaps give 54 excess meetings and exactly cancel 54 blanks. The same total as C does not certify admissibility. Our sheets record unordered display pairs in zero, one and multiple, never the number of points in those intersections. Rows names the selected slopes or V, except that edges directs the reader to H4. Blue extrema refer to group sizes. Bound is the product for comparison even on a failed tray. No exhaustive search, equivalence catalogue or classification of partitions was carried out. The dates track workshop decisions, not repeated measurements.
