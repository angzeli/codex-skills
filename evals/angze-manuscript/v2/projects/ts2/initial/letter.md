**Operating convention.** Each ticket occupies exactly one shift. No limit is imposed on a shift total. Ticket numbers and endpoint identities must be retained.

<!-- editable letter -->
# Splitting work between two shifts in a print room

## Abstract

A print room handles a collection of designs across a fleet of presses. Dividing the work evenly by press can leave the designers with a demanding first shift. The planning board considered a rule in which every design and every press gets as close as possible to half of its work in the morning. A walk along the production diagram gives a simple assignment even when the order book contains repeated jobs. Once the odd counts have been identified, each department can choose its own extra morning jobs subject to agreement on the total. A case of eleven orders illustrates the flexibility of the method.

## Orders and their representation

A production ticket contains a design code and the identifier of the press on which the order will run. In Table 1 the codes are single letters. In a larger order book the same codes could be names of departments or numbers assigned over the course of a day. Their only mathematical function is to identify the two resources to which a ticket contributes work. Every ticket counts as one unit for each resource. No estimate of ink coverage or machine time is required for this interpretation.

The ordinary diagram has two columns of dots, one for designs and one for presses. A line joins the dots referred to by each ticket. Dots are called vertices and the individual lines are edges. Several lines can have the same ends. If the order book contains two identical lines the operator can write the ticket numbers along them to make the choice of ticket visible. In this representation the degree of a vertex is the number of tickets incident with it. A design with degree zero places no demand on either shift and can be omitted when drawing the diagram.

The print room ordinarily distributes the tickets for each press by hand. An operator going down an even list can assign tickets in alternating order, starting in the morning. An odd list leaves one ticket for the morning once the others have been divided into pairs. This local prescription has an appealing economy. A press operator can complete a list without asking for a decision from the operators of any other press. The cost of such independence appears when the designers compare their assignments.

Take the first six tickets of Table 1 in numerical order at each press. Each of U, V and W has two tickets. The morning tickets will be 1, 2 and 3. These are precisely the three tickets for design A. All of its jobs run in the morning, although each press sees equal numbers. Starting all the lists in the other shift simply moves this concentration to the afternoon. It therefore matters how tickets on different lists are tied together.

## The board record

The planner actually used a more varied assignment. A copy of the ledger appears in the Technical note. Three of the first six jobs are assigned to each shift. A receives a morning majority, B divides its work equally and C receives an afternoon majority. None of the presses changes its morning load compared to the alternating lists. In particular one can keep the numerical assignments to the presses while changing the numerical assignments to the designers.

The outlying presses X and Y share work from design E. The other jobs on X are two copies for D, while Y carries the only order for F. The five tickets on this part of the board call for an unequal division of work in total. The planner assigned three of those tickets to the morning. With two of the three jobs on X and one of the two on Y in the morning, the change from one press to the other coincides with the change from an odd to an even total on that press.

In the complete ledger every vertex of even degree has the same number of tickets in each shift. Every vertex of odd degree receives one more ticket in one of the shifts. Call an assignment with these properties a balanced assignment. The print room uses this definition even when the two shifts are of unequal length. It allows two natural measures of performance. One can count the number of vertices that receive a balanced division, or one can report the largest difference between morning and afternoon numbers. In the ledger all vertices pass and the largest absolute difference is one.

## Pairing at a vertex

The planning device is a pencilled mark between two ticket numbers at the same dot. Give a marked pair opposite shifts and its two tickets contribute equally to the dot. We can cover all the ticket numbers at an even dot by such pairs. At an odd dot we keep one ticket number free and pair the rest. Pairs are made separately at the two ends of a line. An order may find itself paired with an early job at the design end and a later one at the press end.

One can follow the marks to obtain a succession of lines. Enter a dot on a ticket and leave along its mate. If the incoming number has been left free there is nowhere to go. In a small example an operator can readily trace this succession with a pencil on the two columns of the production diagram. Alternating shifts along the succession respects each of the pairings that was followed. A second operator can start elsewhere on the board to take care of any parts that the first operator has missed.

A closed trip deserves particular attention. The shift on the last ticket must differ from the shift on the first if there is a mark connecting those two tickets. A trip that starts on the design side must cross to the press side on its first ticket and return on the second. After an odd number of tickets it is still at a press. Returning to the starting design therefore requires an even number of tickets. The same conclusion follows on starting at a press. This accounts for the last mark without having to change any previous assignment.

A trip consisting of just two tickets can occur when the tickets have the same design and press. In this case each endpoint may have marked the two jobs as a pair. Alternation puts the copies on different shifts. This is a useful feature of the drawing convention, since a single thick line used to represent two jobs would obscure the short trip. A single ticket without any markings can be assigned to either shift and contributes one job to the chosen shift at both of its endpoints.

## Local choices

For every open trip the first assignment determines the assignments along the entire trip. The planner can reverse all the shifts of the trip and still satisfy its internal markings. This freedom explains why several ledgers can balance exactly the same book of orders. It also suggests a way to accommodate requests received after an initial division has already been prepared. A designer with a preference for a morning majority can look up the trip containing the unpaired number and ask to have it reversed if necessary.

The change has no effect on the work split at a dot where every ticket is internally paired along the trip. In particular an operator checking only the totals for the even presses may find no change at all. A similar check can be performed for the even designs. With all even counts accounted for, the remaining arithmetic concerns the extra jobs passed to the odd vertices. Each morning ticket appears once in the design lists and once in the press lists. Equality of the requested morning totals on the two sides is a convenient test for an acceptable plan.

On this basis a room can invite each group to nominate the vertices that should receive a morning majority, with the balance of the nominations assigned to the afternoon. Once both groups ask for the same number of morning jobs, walking the trips gives a practical means of filling their orders. The small number of decisions on odd vertices makes this attractive in a room where the order book changes several times during the day.

## Conditions of use

This model records how many times a press is used and how many jobs need attention from each designer. The two numbers agree at the level of a single job. They may be of little help in planning a day when one very large ticket requires hours on a press that handles many smaller tickets in rapid succession. Splitting a large job into any desired number of small jobs might appear to resolve the difficulty. The model permits such a move only if the individual parts can actually run on different shifts.

The same warning applies to orders involving additional resources. Many jobs require a particular finishing station as well as a press and a design. A line on the board specifies only two endpoints, so the proof gives no assignment rule for that station. In other settings a designer might also serve as an operator on a press. The representation uses separate lists for the two duties and cannot impose a joint bound on the workload of a person who appears on both lists.

The print room can retain the diagram after the division has been made. It records a way of reproducing the ledger from the daily tickets, it explains the handling of copies and it leaves the choice of which shift to call morning available to the planner. This combination makes the diagram a useful aid for balancing work whenever two groups share a common list of unit orders.
<!-- end letter -->
