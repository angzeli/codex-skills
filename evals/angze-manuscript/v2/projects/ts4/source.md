# Paper nursery | working archive

### Envelope D, day 8 — what survived

The nursery was a pencil exercise with abstract trees. The seven records in observations.csv were deliberately assembled to illustrate calculations. I recopied the pair with five forks and added checks, including the small extreme. We have neither a register of attempts nor a rule for choosing a random tree. We sometimes erased and redrew an arm on the same sheet. Even the number of distinct intermediate drawings at a given size is unknown. There is no sample behind these rows from which to recover how often anyone succeeded. Do not read row order as creation order.

### Blackboard, day 3 — money spent twice?

After removing leaves and suppressing stems, circle the connections between forks. There are b−1 for b positive. Each represents a path with no intervening fork and with only stems in its interior. Different paths can meet at forks but cannot share a stem. If m paths contain stems, m cannot exceed u, the total stem count. A bare path is an actual parent-child adjacency. It spoils the parent only. If p parents qualify for rings (count all forks as potential parents here), then

    b−1−u ≤ b−1−m ≤ 2(b−p).

This is the obstruction. It survives arbitrary long runs of stems. Counting both ends of a bare connection would incorrectly exclude a fork with two cherries below it just because its own parent was a fork.

### Legend from day 1

Finite rooted full binary trees, no height constraint. A leaf has no children. Internal vertices have exactly two children. In order of increasing number of internal children the internal types are cherry parent, stem, deep fork. Fork always means deep fork. A ring records protection, defined by zero immediate children of fork type. No condition on ancestors or more distant descendants. Choose b forks and u stems in the sense of prescribing their totals, then maximise rings over all shapes. Left and right are useful in drawings but the score ignores order.

Erase original leaves once. Suppress unary vertices, deleting an initial unary run above the first surviving vertex. The frame has b forks and c terminal cherry parents. For b positive its root is a fork. Since 2b=b+c−1, c=b+1. Original leaves number 2c+u. When b=0 there are zero rings. A cherry under u stems works for every u, and a lone leaf also works for u=0. When b=1 no fork child is possible, even with no stems.

### Margin of sheet F, day 7 — an equality warning

Six forks, two stems. The upper bound gives four protected. On the packed frame the successive fork-child counts are 2,2,1,0,0,0. Protect the third by inserting a stem on its single fork connection. Put the other stem above the root. Four connections stay bare. Alternatively put that other stem on just one connection from the first parent. Three stay bare and the same two parents remain exposed. Thus an optimal score alone need not locate the surplus or determine how many connections are bare. A third option is to protect the first parent with both stems and leave the third exposed. No claim of uniqueness. At full protection every fork connection must be occupied, so exactly at u=b−1 there is one stem on each and none elsewhere.

### Queue recipe, day 5

Write M as the lesser of b and floor((b+1+u)/2), from the blackboard inequality and the trivial cap. For b≥1 begin with a fork with two vacant slots. Add b−1 forks one by one, filling slots in first-in first-out order, appending each new pair together. There is always a slot because the net gain is one. Close all remaining slots with cherry parents carrying two leaves each. Let q=max(0,b−1−u). Leave the first q attachments of forks direct, subdivide each subsequent fork attachment once, and extend the root upward with the unused stems. Every subdivision and extension has one leaf on the side. Original fork types persist. The first q attachments use two slots per parent except for a possible singleton at the end. Exactly ceil(q/2) parents fail. For q positive, b−ceil(q/2)=floor((2b−q)/2)=floor((b+1+u)/2). Otherwise all b succeed. This settles sharpness for every input, including zero budget.

### Card B, day 2 — failed rule

“Every stem earns another ring until we run out of forks.” Crossed out. On the five-fork frame with degrees 2,2,0,0,0 (count only fork children), three rings are free and a single stem cannot buy anything. With two stems, giving each double parent one occupied connection still adds nothing. Concentrating them on distinct arms of one parent adds one. Stacking both on the same arm also fails. On a chain of five forks the free count is one and two stems add at most two. Both chain and spread give three out of five with fourteen leaves. One suffers from shape and the other from placement. A comparison of final scores alone hides the distinction.

### Back of card B, day 6 — frozen frame

Keep the entire frame and allow stems to move anywhere. Count parents with i outgoing fork connections as ni for i=0,1,2. Then n0+n1+n2=b and n1+2n2=b−1, hence n0=n2+1. Prices in stems for protecting individual parents are precisely i, since all their outgoing fork connections need coverage. No connection belongs to two price lists. Any k protected parents require at least the sum of the k cheapest prices, and that sum suffices by single subdivisions with any excess above the root. Thus with a=min(u,n1) the fixed optimum is

    n0 + a + min(n2, floor((u−a)/2)).

This conditional statement assumes free redistribution, including removal of old stems. It says nothing about the cost of editing a drawing when some existing stems must stay. The universal ceiling still holds on every frozen frame but equality can fail.

### Copyist’s slip, day 9

Reconstruct each row by descending degrees with the given multiplicities in breadth-first order. Assign next forks in order, left first, then cherry endings. Loads list numbers of occupied outgoing fork connections in that same parent order. Use one stem per selected connection, starting left, then put surplus above the root. Count a ring at every entry equal to its degree. For even and spare the load sum is one in both cases. The complete row uses all five connections. Single has two entrance stems. The last two columns are optima under redistribution and redesign respectively.

### Counting convention, loose insert

For a separate counting question distinguish every frame edge by name. Allow lengths on all 2b edges plus the entrance, ignoring leaf orientation at stems and any order among identical stems. For an exact occupied subset of r fork connections require one stem each, prohibit all remaining fork connections, and allow extra lengths on the r selected edges, b+1 cherry edges and entrance. With s=r+b+2 available positions the residual u−r units give choose(u−r+s−1,u−r) by dots and dividers if nonnegative, otherwise zero. This counts placements on one named frame. It gives no empirical probability and does not divide out symmetries.
