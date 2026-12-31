# Loose leaves from the line game

### L7 | late correction, 19 May

The first version of the blackboard argument counted moves made near the missing position. A critic asked why anyone should stay near it. Keep the little graph but change what we watch. For each line cut i between sites i and i+1, write P_i(X) for the number of counters up to and including i in X. Track differences from F. Include cuts 0 and n with fixed difference zero when taking successive differences. Each legal slide changes exactly one prefix by one unit.

At a cut where F changes bit, call the cut active for X if the prefix differs. Denote this set by S(X). On a run of ones of F the differences can only decrease weakly, and on a run of zeros they can only increase weakly. Thus zeros at all run boundaries force zeros everywhere and X=F. At 10 the difference is a local minimum, at 01 a local maximum. Beware: for distant configurations the minimum could itself be positive! The argument about adjacent active cuts needs a sign restriction or a refinement.

### L2 | rules card, 4 May

Finite open line, n sites numbered from 1, k indistinguishable counters with 0<k<n. Binary strings record occupancy from left to right. One step exchanges unlike neighbours in either direction. No passing, jumping or simultaneous steps. Remove one vertex F of the configuration graph with all its incident edges. Both specified endpoints A and B survive. Equal endpoints allowed. Measure minimum steps, infinity for no route. We never close a physical site.

### L9 | replacement definition, 20 May

Use only OUTWARD differences for S throughout. At 10 require P_i(X)<P_i(F), at 01 require greater. These signs are the changes made by sliding at i from F. If some difference is positive, a positive global maximum occurs at a valley 01 of the bits (follow nondecreasing differences through zeros and back through ones). More formally an interior positive maximum plateau starts by rising at a zero and ends by falling at a one, hence contains a 01 boundary. Negative minima work with bits exchanged. So every survivor has a nonempty set. Adjacent transition cuts would require opposite strict signs one site apart, impossible because the change is at most one. A single step toggles at most one membership. Example of why to discard the old definition: F=00101, X=11000 gives differences 1,2,1,1. Cuts 2 and 3 both differ but only 2 of those two points outward.

### L4 | ordinary distance, 8 May

D(X,Y) is the sum of absolute prefix differences over internal cuts. This is a lower bound by unit changes. To attain it, if X has a positive excess relative to Y, take an entire positive excursion between nonpositive values. It starts with a one in X and the step back to zero uses a zero in X. Somewhere between is 10 across a positive cut. Slide right there. For a deficit interchange bits and slide left. Iterate until all differences vanish. No shortest route can waste motion on any coordinate. First compare D(A,B) with D(A,F)+D(F,B). Strict inequality leaves a shortest path untouched. Equality says every prefix of F lies between its two endpoint values, inclusively. Then S(A), S(B) are disjoint.

### L11 | marginal count, 23 May

Fix n and k. Count deleted strings admitting SOME surviving pair with finite extra cost four. One per string, ignoring which pair or direction witnesses it. Make graph H with transition indices of F as vertices, joining indices differing by at least two. For consecutive indices i,i+1 a common neighbour exists unless all transitions lie in i-1,i,i+1,i+2. In that window both outer indices present give a three-edge path via i+2 then i-1. With either absent one central vertex is isolated. Thus distance three requires exactly four consecutive transitions and the central pair. Conversely neighbours of F at these middle cuts witness four extra steps by the route theorem. Exactly five constant runs, inner three singletons. Starting with one gives lengths a,1,1,1,b with a+b=k-1 and n-k=2. There are k-2 positive splits for k>=3. Starting with zero gives n-k-2 if k=2 and n-k>=3. Otherwise zero. No circular identification, no quotient by reflection. Sample check n=6,k=4 gives 101011 and 110101. Row i uses the latter but its chosen ends have a smaller penalty (check this against the graph before printing).

### L12 | erratum on L11

Row i uses indices 2 and 3, not the middle 3 and 4. Both are joined to 5. The smaller penalty is correct. At five sites with three counters only 10101 qualifies. A single example of a deleted string does not fix the loss for all pairs.

### L6 | construction sheet, 15 May

Under prefix equality in the triangle test, take h to be the fewest edges in H between the two outward sets. Each i in S(A) supplies a neighbour F_i (slide at i) one step closer to A than F is. Walk from A to that neighbour by the ordinary algorithm, never reaching F by length. Same at B in reverse. Follow a shortest H path. For each edge u,v do v then undo u starting at F_u. The two slides use disjoint sites. Intermediate F with both moves applied survives. Total D(A,B)-2+2h. This proves an upper bound only.

### L10 | lower bound, 21 May

Along ANY surviving walk take the union of outward sets. Each set is a clique in H and consecutive sets overlap because nonempty sets differing by at most one membership are nested. Union induces a connected graph. A shortest path inside it between endpoint sets has at least h edges and its internal vertices belong to neither endpoint set. Each such cut became outward during the walk. Both endpoint differences there are zero: neither points outward and F lies between. Thus at least two slides at that cut, beyond the ordinary bound. No double counting since cuts are distinct. If no H connection, no walk. This also handles paths with reversals. Finite excess is exactly twice h minus two. Only 0,2,4 possible by L11.

### L5 | table ledger, assembled 24 May

The CSV is a selection of hand examples, not a sample of play. No session logs, frequencies or recruitment records exist. Preserve leading zeros. Columns entrance and exit give outward sets on A and B sides, bar separates alternatives, NA omits h when the triangle test is strict. In g both sides point the same way at 3. In h approach 4 looks bad against 5 but 2 works immediately. In i moving left from F at 3 gives 111001. A is two steps from F via 101101. In c follow cuts 4,2,1,4,3,1 from A to B. In d transition 2 has no disjoint partner even though 1 and 3 are joined. Compare e and f on another three-transition board. Counting legal moves alone loses their spacing. Early conjecture after b was that one extra commuting slide plus its undo would always suffice when a route exists. Case c ended that conjecture. The analysis concerns a single deletion only. With two deletions even the intermediate board for a commuting pair could disappear.
