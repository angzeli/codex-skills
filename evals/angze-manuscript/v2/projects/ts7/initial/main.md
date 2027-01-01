<!-- manuscript begins -->

# How many displays can share a flag?

A tray of twenty-seven displays was returned to our workshop with a curious discrepancy. We had counted enough meetings for every display to meet every other one exactly once. The blue flags were distributed in three equal groups and every red flag appeared on three displays. Yet two displays taken from different groups could be put side by side without revealing a single flag in common. The discrepancy emerged when we began to keep a separate record of empty intersections.

Here we describe the design of the trays and a limit on their capacity. The flags offer a simple way of distinguishing a condition on an entire collection from a condition that can be checked at a single display. In particular there is a way to read a limit on the use of blue flags from the red contents of a display chosen outside a group. We arrived at that observation while comparing two methods of making small collections.

## What the ledger counts

We use flags of two colours. Two copies bearing the same identity count as the same flag, and a flag retains its colour wherever it appears. A display carries one blue flag and r distinct red flags. The integer r is at least two. We can draw on any finite stock and count only the identities actually used. For an integer a at least two we allow each red flag to recur on at most a displays, counting its first appearance. We place no corresponding limit on the use of a blue flag.

We ask for exactly one shared flag between every two distinct displays. Sharing a colour is of no interest in itself since all displays carry both colours. The displays carrying a particular blue flag form a group. At least two groups must be present. The quantity we would like to make large is the total number N of displays in the collection.

The records in [Table 1](caption.md) include a column for each of three possible outcomes of a comparison. When the two displays share several flags we make one entry in the last of these columns, however many flags we find. Each pair is inspected without regard to order. This convention matters in reading the figures for the returned tray F. The twenty-seven entries in its multiple column stand for eighty-one individual meetings. Together with the 270 single meetings they give the 351 meetings expected for twenty-seven displays.

There is another way to obtain the same total without ever setting two displays alongside each other. Each of the three blue flags on that tray contributes thirty-six pairs among its nine holders. Each of the eighty-one red flags contributes three pairs among its three holders. Together these contributions give 108 plus 243. This accounting is particularly easy to carry out when flags have already been sorted for storage. It would have given exactly the same result for tray C, which passed every comparison.

## Starting with the groups

For six displays it is convenient to do away with the sorting step and make flags as they are needed. Write the numbers of the displays in two groups of three, the first three numbers together and the last three together. Issue one blue flag to each group. For each choice of a number in the first group and a number in the second, write both numbers on a fresh red flag and supply a copy to each of the numbered displays. Each display now carries three red flags. Give it one further flag of its own in red.

In this way we get the entry D with four red places and a reuse allowance of two. There are nine red identities bearing two numbers and six bearing one. Within a group the blue flag suffices, and across groups the two numbers on a shared red flag determine the pair uniquely. We can check the count by adding the six pairs within groups to the nine across them.

Alternatively write the numbers in three successive groups of two. Issue flags by the same rule across groups. Each number has four possible partners outside its group, so that the red places are filled without any private flags. The twelve red identities used here constitute a smaller stock than the fifteen in D. The three pairs within groups complete the list of fifteen comparisons in E. The number of displays and the maximum use of red are unchanged, although a visitor sorting the blue flags would immediately distinguish the two collections.

In larger examples it is useful to begin with a stock of red flags and to use the same stock again in each successive group. We shall describe the labels in some detail because a small change in their interpretation accounts for the discrepancy with which we began.

## A square of labels

Write the residues from zero through r minus one along both sides of a square array. A red flag is identified by its two coordinates (x,y). The word row in the ledger refers to a group of displays constructed from this array. A row can draw on the entire array. In an ordinary row choose a slope s and use all the graphs

$$
y = sx + b \pmod r
$$

as b runs through the residues. Each graph gives the red contents of one display and all displays in the row receive the blue flag reserved for s. Every first coordinate supplies one point on a graph. Conversely, given a point of the square, subtraction of sx from y tells us which display in the row holds it.

There is one more row available, marked V. Its displays take the points with a prescribed first coordinate b, again using every possible b. They share a fresh blue flag. Every point belongs to exactly one of these displays as well. Taking a rows therefore gives a uses of each red flag and ra displays. Within a row the red contents are disjoint. A display in V has just one point in common with any ordinary graph because the prescribed first coordinate fixes the second on that graph.

For prime r the ordinary rows are equally easy to compare. Take two different slopes s and t and intercepts b and c. The equation for a meeting is obtained by subtracting the two expressions for the second coordinate. The difference of slopes has an inverse modulo the prime, so there is one first coordinate and hence one point of intersection. We may choose any a of the r ordinary rows and the additional row, provided that a is at most r + 1.

At order five we first used slopes zero, one and two. There are fifteen displays in P and each has ten comparisons outside its group. Adding the remaining two slopes and V gives thirty displays and raises the red use to six. At the other end of the range, order two has just four red flags. Its two ordinary rows and V already give six displays. Each display in this little collection has one companion sharing its blue flag and four others met through red.

The prime calculation suggested trying the same labelling at order nine. With slopes zero, one and two, every difference between distinct slopes is invertible there as well. Changing the last slope to three puts a horizontal graph opposite a graph that can take only three distinct ordinates. In particular the horizontal through zero misses the graph with slope three and intercept one. With intercept zero instead, that graph visits the horizontal at zero, three and six.

In the latter comparison two extra meetings have been credited to a single pair. Across the two affected rows there are twenty-seven such pairs, enough to account for all fifty-four missing meetings in the ledger. The other two comparisons of rows remain sound. A general rule for deciding how many complete rows can be used with residue labels is given in the [Technical note](technical.md). For the workshop the important feature was that the loss could be repaired without changing either the number of flags issued or the number of copies of any flag.

## Looking from outside

Put the displays with one particular blue flag face up on a bench. Their red sets are disjoint. Now take a display with a different blue flag and put a paper clip on each of its red flags as you find a match on the bench. Every display on the bench needs a clip. No clip can do duty twice, since the two displays claiming it would already share the blue flag. The length of the bench in displays is therefore at most r.

This is where it matters that a second blue flag is in use. With a single blue flag we could add displays indefinitely by supplying each with entirely fresh red flags. Each finite stage would meet the reuse condition and every comparison would succeed. Even a very generous but fixed finite stock in the workshop might obscure this distinction between the size of a particular supply and a bound valid for every supply.

Return to one display U on the bench and let g be the number on the bench including U. Every display outside must meet U through one of its red flags. A flag f used m(f) times brings m(f) minus one such displays to U. None of them is on the bench and none can be brought in by a second red flag of U. Thus

$$
N-g = \sum_{f\text{ red in }U} (m(f)-1) \le r(a-1).
$$

Adding the allowance for the bench gives N at most ra. The square construction consequently attains the largest possible size for every prime r and every a from two through r + 1. The count itself makes no use of division and applies equally to the two trays of order nine as a comparison standard, although only C qualifies as a collection satisfying our conditions.

## What survives at capacity

At capacity the bench must be full and all the red places on U must bring in their full allowance. This suggests taking the square labels as a general description of optimal collections. In particular one expects the same arrangement of rows to persist up to changes of names, since the numbers of companions supplied by the two colours have been fixed. The two smaller arrangements D and E fall short of capacity and so offer no direct check on this expectation.

There is a further restriction even if we leave the labels unspecified. In the picture with a full groups each group divides the same red stock of r squared flags into sets of size r. Follow one red flag through these divisions. In each division it sits beside r minus one others. An old neighbour cannot return in a different division because two displays would then share both flags. There are only r squared minus one possible neighbours. Hence for this picture we need

$$
a(r-1) \le r^2-1.
$$

At a equal to r + 1 every possible neighbour appears once. This accounts for the particular interest of the last row added at order five. It also gives a way of inspecting the completed square by following one flag at a time, in contrast to the original inspection by pairs of displays.

The returned tray illustrates why we kept the three comparison columns even after adopting the shorter stock count. The missing comparisons were invisible both in the number of copies issued and in the total number of meetings. A single change of slope restored the required overlaps. For larger trays the usefulness of the square therefore depends on understanding which divisions of the stock can be made to work together.

<!-- manuscript ends -->
