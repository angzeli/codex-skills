<!-- manuscript begins -->
# Walking round a missing counter position

A useful way to get a feel for a line of counters is to write down the moves that would be available at a position one has agreed never to visit. The list can be quite short. With a solid group of counters against the left end there is only one entry. With counters and spaces alternating all the way across the board, every gap between successive sites offers a move. In our first examples we used the length of this list as a rough guide to the difficulty of getting round the position. Some of the results of doing so are worth recounting.

We use an open line of n sites and a supply of k identical counters, with at least one counter and at least one vacancy. A counter may slide one site either way into a vacancy. Each slide takes one step. We record a counter by a one and a vacancy by a zero, reading from the left, and call the resulting string a board. A position ruled out of play is a whole board F. Every site on the line remains available. We shall speak of a journey from A to B, both different from F, and allow a journey of length zero if the ends coincide.

## A set of short journeys

The small collection in [Table 1](caption.md) grew out of drawing the boards one step away from F. Take 10101 away and start at 01101. One way back to the missing board would be to exchange the first two bits. Instead we can first make the exchange at the far right, obtaining 01110. Now the exchange at the left gives 10110. We have reached another neighbour of the missing board in the same two steps we should have used had the board been available.

There is a simple physical reason why the order of the exchanges makes so little difference here. A move reads two sites and writes on those same two sites. If a second move reads a separate pair, everything it needs to know is still there after the first move. Either order gives the same final board. Draw the two orders as paths and they form a square. When one corner is missing we can still walk between its two neighbours along the other half of the square.

Keep the same start but try to finish at 11001. The desired exchange at the second cut now shares a site with the first exchange. In the starting board the second and third sites both carry counters. We cannot begin by exchanging these two bits. We can still use the far end of the line. Make the fourth exchange, then the first, then the second, and finally reverse the fourth. It costs two steps to borrow the far end in this way.

We might have expected that whenever a way round exists there would be room somewhere for just such a temporary move. The third journey in the table gave us some trouble on that account. To get from 11001 to 10011 the two exchanges we would like to use are at the second and third cuts. The first cut interferes with the second, and the fourth interferes with the third. Yet we can complete the journey. In order, the cuts at which to exchange bits are 4, 2, 1, 4, 3 and 1. The two temporary exchanges overlap in time, although the moves themselves are made one at a time.

It is instructive to ask how often a board of this last kind can occur. The [Technical note](technical.md) counts the possibilities for specified numbers of sites and counters. At six sites with four counters there are just two choices for the missing board that can produce the largest finite increase. One appears in the final row of the table. Here we deliberately use a longer approach and leave by a cut which allows a shorter diversion. Even a board with the capacity to cause considerable difficulty may be quite easy to pass on a particular journey.

## Recording the moves

Number the cuts between sites from 1 through n−1, with cut i immediately after site i. A transition is a cut where F changes bit. For each transition i let F_i be the board obtained by exchanging the two bits there in F. Draw a graph H with one vertex for each transition. Join two vertices when their indices differ by at least two. We can now draw the squares used above without writing out the boards. Each edge of H stands for a way to go from one neighbour of F to another in two steps without visiting F.

For the alternating board on five sites the graph is a path in the order 2, 4, 1, 3. The three journeys described above use one, two and three edges of this path respectively. On the board 10100 the graph consists of an edge and an isolated vertex. A drawing of the squares gives no way out from the second cut. By contrast 10010 also offers three moves but the first is disjoint from both the third and the fourth. The difference between these drawings explains why the original list length was an unreliable guide.

One can read off a bound on the length of a diversion in this drawing. Only consecutive indices can fail to be joined directly. For i and i+1 look outside the four cuts from i−1 through i+2. Any transition there is joined to both. If there are no such transitions we can try i+2 and then i−1 in that order. They work if both are present. Otherwise one of the original indices has no neighbour at all. This reasoning applies also at the ends of the line where an index outside the board is simply unavailable.

## Counting slides on the way in

To use these drawings for journeys beginning a long way off, we need some account of distance. Write P_i(X) for the number of counters in the first i sites of X. Think of an observer at a single cut who can see the entire portion of the line to the left but records only its population. A slide anywhere on that side leaves the record unchanged. So does a slide wholly to the right. Just one observer changes a record at each step, and the change is a single unit. The records together determine the board by subtraction, using zero and k as the outside records.

Let D(X,Y) be the sum over internal cuts of the absolute differences between the records for X and Y. We need at least this many steps to get from X to Y. To see that this suffices on the complete board graph, follow the differences from left to right, subtracting Y from X. A stretch of strictly positive differences begins with a counter in X and returns to zero by way of a vacancy in X. Somewhere from that counter to that vacancy there is a 10 with a positive difference at its cut. Sliding right reduces the sum by one. A stretch of negative differences gives a left slide by the same argument with vacancies and counters exchanged. Repeat until the records agree.

Occasionally the drawing can be put away altogether. If D(A,B) is strictly less than the sum of the distances from A to F and F to B, even an unrestricted shortest journey cannot go through F. This happens in case g. For the rest of the discussion take equality. Each record at F then falls between the corresponding records at the ends, since equality must hold separately in every absolute value inequality.

For an endpoint X mark a transition of F if the slide there from F takes its record towards that of X. Thus at 10 we want a smaller record in X and at 01 a larger one. Call the marked indices S(X). The same rule makes sense for any surviving board. There is always a mark. Indeed the differences from F start and end at zero. A positive maximum on a maximal flat stretch is entered at a zero of F and left at a one of F, giving a change from zero to one at a cut on the stretch. A negative minimum gives the reverse change. At least one of these extremes occurs away from zero unless the board is F itself.

Choose a mark at A and another at B. We can reach the corresponding first neighbour from A in one step less than the distance to F, since exactly one difference has been reduced by a unit. There is no danger of touching F in so few steps. The same reasoning gives a safe finish from the other neighbour. The two sets of marks are disjoint under our equality assumption. In case h there is a choice on the starting side. Using cut 4 would bring us up against cut 5, whereas cut 2 can work with 5 immediately.

## Length of the journey

Let h count the edges of a shortest path in H from the starting set of marks to the finishing set, taking infinity if there is no connection. Choose the two marks to realise this minimum when finite. Insert the two steps of a square for each edge between them, making the next exchange before undoing the previous one. Adding up the three parts of the walk gives

$$
D(A,B) - 2 + 2h.
$$

This gives our rule for the minimum distance in the equality case, with no journey possible for infinite h. In particular the largest finite addition to ordinary distance is four steps, attained in the third example. One can carry out the entire prescription with the two strings at hand and a list of the transitions of F.

To understand minimality, consider the temporary exchanges on a diversion. Each intervening vertex of the path in the drawing requires an extra exchange which must later be undone. Indeed its cut belongs to neither endpoint set on a shortest connection, so the records at both ends there equal the record of F by the between condition. Each such excursion costs at least two slides beyond the ordinary distance calculation. Taking the shortest connection allows as few intervening vertices as possible and gives the stated cost.

The distinction between an unavailable connection and an expensive one matters even on a small board. In case d both ends survive and each has a route to the missing board in the original game. Closing that board leaves them apart. In case f the two nearby cuts have a common partner and four steps suffice. These examples also illustrate the value of retaining the locations of the moves when recording a position.

Our calculation uses the freedom to undo a slide and the availability of the fourth corner of each square. A rule allowing slides in only one direction would take away the first freedom. A second missing board could take away the other corner. The little drawing around a single position would then need further information before we could use it to prescribe a journey.
<!-- manuscript ends -->
