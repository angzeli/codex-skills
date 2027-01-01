<!-- manuscript begins -->
# How many deep forks can have a clear first generation?

In a set of drawings made for a paper nursery exercise, the most useful comparison involved moving just one short stem. Two drawings had the same number of leaves, the same number of places where the crown divided into substantial arms and even the same arrangement of those divisions. In one drawing three divisions had a clear first generation below them. In the other there were four. The difference was visible near the top of the drawing, although most of the divisions counted in either drawing lay at the bottom.

The exercise used a convention that is worth describing in some detail. A nursery here is simply a collection of rooted tree diagrams on paper. Every vertex has either two children or none. We call a vertex with children internal and a vertex without children a leaf. All trees are finite. At an internal vertex one can ask how many of its children are themselves internal. With none we have a cherry parent, with one a stem and with two a deep fork. We often call the last of these simply a fork. The adjective deep refers to the continuation of both arms, irrespective of the distance from the root.

Suppose that we wish to put a small ring round each fork that has no fork among its immediate children. We call such a fork protected. A cherry parent directly below a fork is quite acceptable, as is a stem, even one that leads straight to another fork. A fork immediately above the ring does no harm. This last convention matters when one tries to check a count by looking for pairs of adjacent forks and crossing out vertices on the drawing.

## Reading the nursery sheets

Consider first the two five-fork drawings called spread and concentrated in [Table 1](caption.md). Draw a fork with two fork children. Give the left child two fork children of its own. Finish every unused arm with a cherry. Here and below, finishing with a cherry means attaching the parent of two new leaves. For the moment leave out all the stems. There are three forks in this little tree that already deserve rings. Once these are located there are only two other places to inspect.

Insert a stem between the top fork and its left child. To do so, detach the child with its entire subtree, put a new vertex in the vacant place, and give the new vertex a leaf and the detached subtree as children. The top fork still sees a fork on its right. Now insert a second stem below the left fork on one of its two descending arms. That fork too still sees a fork. We have spent both stems without adding a ring.

Move the second stem to the right arm of the top fork, leaving the subtree that used to hang below the stem in place on its old arm. The top fork now qualifies. The left fork has lost a stem but no ring. This is the change recorded in the opening comparison. Both drawings have six cherries and fourteen leaves. Twelve leaves belong to the cherries and the other two hang singly from stems.

One might infer from this pair that a good rule is to start near the root and finish one fork at a time. There is some merit in the second part of that rule. The first part depends on how the drawing was made. For example, a fork with one arm ending in a cherry may need just one stem. We shall return to this possibility after considering how the number of cherries enters the account.

## A smaller drawing

Erase the leaves, keeping their parents. A cherry parent is now an endpoint, a stem has one child and a fork has two. Contract each run of stems to a single connection between the surviving vertices on either side. A run at the top disappears and its first surviving descendant becomes the root. We call the result the frame. Provided there is a fork, the frame begins with a fork and ends in cherry parents. No choice about the order of the contractions can affect it, since each stem has a unique continuing child.

Write b for the number of forks and u for the number of stems. If there are c cherry parents, the frame has b+c vertices and hence b+c−1 edges. Counting the same edges from their upper ends gives 2b. Thus c=b+1 and the number of original leaves is 2b+2+u. In particular the number of leaves gives no additional freedom once the two internal counts are known. The comparison above holds this quantity constant without having to prescribe it separately.

There is a second, smaller tree on the same sheet. Cover the endpoints of the frame with a slip of paper and look only at the forks. Every fork except the first has exactly one parent still in view. Consequently there are b−1 visible edges. Some of these edges stand for journeys through stems in the original drawing. Others join two forks that really were neighbours. Put a pencil mark on each edge of the first kind.

A mark is a receipt for at least one stem. Two marks cannot be paid for by the same stem, since the path represented by an edge ends as soon as it reaches the next fork. A second stem along that path leaves the receipt unchanged. So does the addition of a stem above the whole crown, where there is no parent fork to benefit from it.

## How the rings are lost

An unmarked edge takes a ring away from its upper end. Follow it down and there is no reason to take a ring away from the lower end. Follow a second unmarked edge out of the same upper end and there is no second ring to take away. The cost of leaving edges bare is therefore measured by the number of distinct parents that they expose.

At least b−1−u edges are bare. If p forks retain rings, the other b−p forks can account for at most 2(b−p) bare edges. Combining these statements gives

$$
2p \\le b+1+u.
$$

There is also the simple limit of b rings. Together these observations suggest a convenient design number for the nursery sheets. For positive b and nonnegative u, both integers, set

$$
M(b,u)=\\min\\{b,\\lfloor(b+1+u)/2\\rfloor\\}.
$$

Our question is how many protected forks can occur among all the trees with these two counts. The answer is exactly M. In practice the number also gives a useful target when adding stems to a drawing already in hand, since the calculation makes no reference to its outline.

To see how to reach the number, put r equal to the smaller of u and b−1. Prepare b forks in a queue starting with the root. Attach the remaining forks in order, using both child positions of the earliest available parent before going on to the next. This is possible throughout because attaching a fork consumes one position and opens two. Put a cherry in every position still empty when the queue runs out. Read the b−1 attachments in their original order and leave the first b−1−r bare. On each later attachment insert a stem, with its own side leaf. Put any stems left over above the root in a single run, each again carrying a leaf.

The bare attachments occur in pairs belonging to one parent, except possibly for the last attachment of the bare part. They expose exactly the ceiling of (b−1−r)/2 parents. When u is at most b−1, subtracting this ceiling from b gives the floor in the displayed expression. For larger u there are no exposed parents. This produces a tree with the requested counts in either case and completes the argument for the design number.

## Returning to individual sheets

There is another way to do the arithmetic that is particularly convenient for checking the rows of the table. Sort the forks of a frame into three groups according to the number of children that remain visible under the slip of paper. Let their sizes in increasing order of that number be n0, n1 and n2. The first group gets rings automatically. Each member of the next group needs one mark and each member of the last needs two. A partly marked member of the last group contributes nothing to the additional count.

For a specified frame, start by taking as many of the one-mark opportunities as possible and then take as many whole two-mark opportunities as the remaining stems allow. Indeed, the sets of edges demanded by different parents are disjoint. In any selection of a given size the total demand is at least the sum of that many smallest prices. Those prices can actually be paid by inserting stems on the indicated edges and putting the surplus at the entrance. This proves the rule even if some of the groups are empty.

The chain drawing illustrates a difficulty with applying the design number directly. Each of the first four forks has just one continuing fork below it in the frame. The last has none. Two stems can protect two of the first four in addition to the last. The result falls one short of the design number, even though every stem earns a ring. The spread drawing has the same score for an entirely different reason. In that case the remedy is available without moving a fork.

The six-fork drawings provide a further check. Three rings come without expenditure and a fourth costs one stem. In the row called spare we left a second stem at the entrance. Bringing it down onto one of the arms of a fork needing two marks would change the appearance of the drawing without improving the count. The [Technical note](technical.md) describes the conventions for distinguishing such placements when edges have names. With five stems the same frame can carry six rings.

At the other extreme a single fork has two cherry parents below it in the frame. It is protected regardless of the number or location of stems. If there are no forks at all the original question has answer zero, including for the tree consisting of a leaf alone. The frame calculation assumed a fork and is unnecessary in this case.

The drawings began as an exercise in finding economical places to insert stems. They also show why an inspection of stem use by itself can give an incomplete account of a drawing. On the chain every insertion can appear productive while a different arrangement of the same forks does better. In the six-fork example an unused opportunity to place a stem within the crown is consistent with the largest possible number of rings. A useful inspection of a finished sheet should therefore record where the bare connections begin as well as how many stems have been drawn.
<!-- manuscript ends -->
