<!-- manuscript begins -->
# Where a garden label lands on a tiled plan

## A choice at the printing desk

A garden plan can be made from a short list of rectangles. It can also arrive at the printing desk in pieces, each small enough to be edited separately. In preparing a synthetic garden atlas we wanted to give the compositor a way of choosing an ink colour for each label without having to trace the outside of the garden again after every edit. We tried two procedures on two exports and found that one gave the expected colour in every case. The difference between them was small when we put the returns from both exports together. Just three of the twenty-four decisions needed correction under the simpler procedure. That seems an encouraging starting point for keeping the familiar procedure for most atlas work.

The question arises early in the preparation of the plate, before the choice of type size. Each label has an anchor, the point by which it is moved around the page. At this stage we can tell where the anchor falls even if we do not know how far the name will extend on either side of it. There are three colours available. One is for a label placed inside a bed, another for a label on its outline and the third for a label in the surrounding space. Our exercise deals with the choice of colour alone.

## Making the deck

We began with a broad bed six grid units across and four high. Its lower left corner is the origin. Against its upper right corner sits the lower left corner of a second bed, a square of side two. The little bed projects to the right and above the main one. Viewed from a distance the two look like steps in a staircase, but the length of their common edge is zero. They have only the point (6,4) in common. We kept that point on the list of places to try when we drew up the label deck.

For the rest of the list we worked back from the edits we wanted to make. We would need a place on a straight join and a place where four corners met. We also wanted to know what happened where a short join stopped against the side of a longer piece. Two ordinary positions well within the bed made up the balance of the five inside labels. Along the outline we included a site where a join would reach the upper edge, the far tip of the small bed and a position low on the right side of the large bed. With the staircase contact these gave us four outline labels.

We put two of the three remaining anchors in the spaces on either side of the contact and one to the left of the entire garden. The deck was complete on 8 April. We assigned colours on the drawing at that point. A position strictly within either of the two original boxes took the interior colour. We traced the inclusive edges for the boundary colour and gave the remaining sites the exterior colour. The contact needed a glance at the two open spaces next to it to confirm that it belonged on the boundary.

Two days later we had the plates in hand. The whole export kept the original boxes. To make the cut export we took the western four units of the large bed and divided that square into four squares of side two. The eastern end remained in one piece stretching from the bottom to the top. The little bed kept its original coordinates. We included every edge in each piece that owned it. Thus a pin placed exactly on a cut could go through more than one piece. We used the same coordinate list on the two exports.

## Working through a plate

The first procedure is easy to carry out with a ruler. Look for a piece whose left and right sides fall strictly to either side of the pin and whose bottom and top likewise bracket it strictly. If one such piece exists, use the inside colour. Otherwise ask if the pin touches any piece at all, allowing equality at each of the four limits. A touch earns the boundary colour. With no touch the anchor is outside. We call this the strict procedure after its first test.

The other procedure keeps a little diagram alongside the list of pieces. Draw a cross at the pin with one arm pointing north. For each piece under the pin, shade the quarters into which that piece extends from the pin. Leave earlier shading in place. An interior pin on a single piece shades the whole diagram at once. A pin along a side shades half of it and a pin at a corner shades just a quarter. We use the name mask for the diagram in its machine representation.

We gave the four quarters values of one, two, four and eight starting in the northeast and moving anticlockwise. A value is included only once however many times the quarter is shaded. The total for a complete diagram is fifteen. This calls for the inside colour. Zero calls for the outside colour and the remaining totals call for the outline colour. The [Technical note](technical.md) gives the comparisons used to build the diagram and a way of ending a search early when only the colour is wanted.

On 11 April we wrote down what we expected to see. The straight join, the four corners and the stopped join should all lose their inside colour under the strict procedure when we switched to the cut plate. Each should take the outline colour instead. We expected no other change with that procedure. We expected the diagram to reproduce the original colours on both plates. We also wondered whether we could dispense with shading altogether by keeping a tally of pieces under the pin. We expected trouble with this shortcut at the upper edge.

## Reading the returns

On 15 April we worked through both plates using integer comparisons all the way through. For each anchor we finished the list even when the colour had already been settled. We wanted the number of pieces under the pin as well as the two colour decisions. There were two records to examine on the whole plate and six on the cut plate. The results appear in [Table 1](caption.md). A second reading of the cut drawing on the following day gave the same pattern of shading.

Both procedures reproduced the original twelve decisions on the whole plate. On the cut plate the strict procedure retained the correct colour for the two ordinary inside sites and for all seven sites along the outline or outside it. The other three went to the outline as anticipated. The mask returned all twelve original colours. Taken together the exports gave twenty-one agreements for the strict procedure and twenty-four for the mask. The extra work of keeping a diagram buys an improvement of just one decision in eight on that accounting. It would be useful to know how much of the expense could be saved by stopping early.

The tally offers a tempting economy. Keep the strict procedure but promote any site with two or more hits to the inside colour. That would have rescued all three losses on the divided plate. It would also have moved the label at the top of the join off the outline and given the meeting point of the two beds an inside label on both plates. Our notes from the second reading show why this happens.

Put a pin through the straight join at (2,1). Lift the paper on the left and the right half of the neighbourhood stays covered. Put it back and lift the paper on the right and the left half stays covered. Now take the pin to (6,4). Again it passes through two pieces of paper. This time lifting either piece leaves only a quarter of the neighbourhood covered. Even with both pieces down there is daylight to the northwest and southeast. The tally records how many sheets the pin pierces. The colour depends on where the paper lies around it.

## What the diagram assumes

In the composite edition we treat all planted ground as one closed set. An anchor is interior precisely when we can fit an open disc of some positive radius about it entirely within that set. A planted point where this fails is on the boundary. A point off the planted set is exterior. This convention gives a cut made for the convenience of the editor no standing of its own in the finished print. It would be a poor convention for an edition intended to show the ownership of individual plots.

To see how the diagram implements the convention, imagine bringing the four sides of a little square in towards the pin together. There are only finitely many horizontal and vertical lines supporting edges of pieces. We can bring the sides close enough that the only such lines left within the square pass through the pin. Each open quarter of the square then has a single membership status for each piece. If a piece covers that quarter it includes the pin because it is closed. The two directions leading into the quarter from the pin therefore suffice to determine the shading for that piece.

If all four quarters are shaded, their common dividing lines within the square are covered as well, since a finite union of closed pieces is closed. There is room for a disc. A blank quarter leaves points off the garden arbitrarily close to the pin. Every piece of positive width and height under the pin contributes at least one quarter, so an entirely blank diagram also has an unambiguous meaning. Overlapping pieces and repeated records can shade a quarter more than once without changing the conclusion.

## Late additions to the drawing

An attempt to include a line of edging gave us a wrong colour on 17 April. The line ran from (9,2) to (11,2). At its midpoint the pin was on the line and the strict procedure returned the boundary colour. The diagram remained empty because the line offered no extension to the north or south. We had given the machine a rectangle of zero height. We would exclude such entries at import. This trial was separate from the plate returns.

There is a further difficulty with extending the drawing convention to an oblique garden. Four diagonal walks from the pin can all begin on planted ground while a narrow wedge opening to the east lies bare between two of them. Nor can we replace the comparisons with visits to four nearby grid points at a fixed displacement. A jump of two units in both coordinates from the centre of a square of side two carries us clear of the square in every direction.

For the present the compositor has a choice of two short routines for rectangular plans. Keeping the diagram seems especially useful where the editor expects to place lettering deliberately along internal joins. We have no measurements of running time and have yet to see the distribution of label positions in the next atlas. Both routines take the supplied coordinates literally. If a narrow gap has disappeared in preparing the grid, the print can tell us nothing about its former width. That question will have to go back to the drawing desk.
<!-- manuscript ends -->
