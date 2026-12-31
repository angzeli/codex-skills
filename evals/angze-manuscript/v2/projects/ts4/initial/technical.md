## Reading and reproducing the drawings

Use left before right for bookkeeping. In [Table 1](caption.md) the reduced forks in queue order have their degrees in descending order except that the chain has four successive ones followed by zero (also descending). Give each fork the next available forks in that queue as children until its degree is met. Fill remaining slots with cherries, each consisting of a parent and two leaves. Thus a degree of one puts the fork child on the left. The order is a convention for reproducing examples and adds no restriction to the bound.

Read the pipe-separated loads in the same order. Mark that many outgoing edges to forks, starting on the left. Insert one stem on each marked edge and put any remaining stems in series above the reduced root. Each stem carries a right leaf. This convention selects a representative even when several ways of placing the stems have the same score.

### Counting placements on a named frame

Keep the edge names and forget which side carries the leaf at a stem. A placement now specifies a nonnegative length on each reduced edge and on one additional entrance above the root. With b forks there are 2b edges including those to cherries, hence 2b+1 positions. Stems are indistinguishable. This convention differs from counting unlabelled tree shapes, where symmetries could identify several placements.

For a prescribed set of r occupied fork-to-fork edges and no other occupied edges of that kind, reserve one stem on each. If u is at least r, distribute the remaining u−r among those r positions, the b+1 cherry edges and the entrance. The number of distributions is the binomial coefficient with upper entry u−r plus the number of positions minus one and lower entry u−r. This follows by separating a row of identical dots with one fewer dividers than positions. For u below r the count is zero. No drawing frequencies enter this calculation.
