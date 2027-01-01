Strip Design Letters · Geometric methods
<!-- begin manuscript -->
# The colour account for interrupted double strips

## Abstract

On a drawing of a two-row strip, a missing square on one side can be balanced by a square on the other side of the colour account. In the course of checking six such drawings, two with identical missing columns produced different numbers of coverings. We describe the calculations for all six and examine why this happens. The calculation uses the colours of the missing squares and the length of the remaining runs of intact columns. In the drawings with four omissions a count of six and a count of zero occur at the same overall colour balance. The resulting procedure gives exact counts for arbitrary lengths with at most one omission in each column.

## Six drawings

A covering uses rectangles of unit width and length two to fill the present squares of a ruled strip. Rectangles may stand across both rows or lie along one row. A rectangle always occupies two squares joined by an edge, neither of which can be occupied again. The ends of the strip are open. A covering is specified by the pairs of squares occupied together. The order of placement does not enter the definition. Two different sets of pairs related by a reflection of the drawing still give different coverings.

The six drawings in Table 1 have twelve columns apiece. They can be ordered by increasing numbers of missing squares, starting with A, which carries none. The letter T before a column number denotes a hole at the top, and B denotes one at the bottom. We numbered columns from one. To calculate the colour of a hole, add zero to its column number in the top row and one in the bottom row and take the remainder on division by two. Both squares in a column therefore have different colours, and the colours change along each row too.

We began with F. The square at the top of column four has been taken out of that drawing. It leaves twenty-three squares to be occupied by rectangles, which would require half a rectangle. We consequently obtained no covering. A provided a comparison of the same width with all the squares present. With the missing square reinstated the count grew to 233. Both figures came from an enumeration of the possible partners of the first remaining square, repeated until the entire drawing had been examined. Appendix A gives the details of that enumeration.

We next entered E, a drawing whose four omissions are all on the top row. The first two missing squares occur at a distance of three columns from one another. The last two have the same separation. In this instance there are only two coverings. Drawing B, with just the first two neighbouring holes at the top of columns two and three, admits fifty-five. With only two squares removed there are still many possible arrangements beyond the third column. The first column and part of the surviving bottom row account for the rest of the drawing.

D and C completed the series. For D the enumeration terminated without a single complete arrangement. Changing the rows of two holes while leaving all four affected columns fixed gave the six coverings of C. In the first drawing the missing squares occur in the top, bottom, top and bottom rows respectively. In the second they occur twice at the top followed by twice at the bottom. Both drawings lack two squares of each colour. Both have exactly twenty squares to cover. The enumeration requires the same number of rectangles for a complete arrangement in either case.

## The intact columns

For a strip without holes write D(m) for the number of coverings of m columns. A drawing without any columns has one arrangement, the empty set of pairs. A drawing of one column has a single vertical rectangle. For every larger drawing a vertical rectangle at the left end leaves a strip one column shorter. A horizontal rectangle starting in the top square of that column leaves the lower square without a vertical partner, so that the lower rectangle must run horizontally too. These are all the possibilities and their sets of occupied pairs are disjoint. The latter arrangement leaves a strip two columns shorter.

It follows that D(m) is the sum of D(m−1) and D(m−2) for m at least two. The sequence beginning at zero columns runs through 1, 1, 2, 3, 5, 8 and 13. Continuing the additions through twelve columns yields 233, the figure entered for A. Stopping at nine columns gives 55. This is the number that appears in the row for B, whose last nine columns remain intact. There is only one way to fill its first three columns without crossing into the rest of the strip.

Long runs of intact columns allow a series of choices of the two types counted by the recurrence. Even two successive columns allow either verticals or horizontals. In a longer run the decision at one end affects how many squares remain for the following decision. For an isolated run this dependence is exactly what the two terms of the recurrence express. To use these counts on the interrupted drawings one must still determine where a run can be treated as isolated. In E there are intact columns between every two successive holes. Only some of these columns contribute choices to the count.

## Crossing a line in the drawing

Take a strip of any positive integral length n with at most one missing square in each column. Draw a line between two successive columns and count the rectangles crossing the line. A line can meet at most two such rectangles. To its left, each rectangle wholly on that side covers two squares and each crossing rectangle covers one. If the line follows column j, the number of squares to be covered to its left equals twice j less the number of holes in those columns. The crossing count therefore has the same parity as the number of holes already passed. For convenience draw a line outside each end as well. Both outside counts are zero.

For an odd number of holes the last outside count would have to be odd. This gives the same impossibility that was visible from the total area of F. For an even number, read the holes in column order and put the first with the second, the third with the fourth and so on. Consider one of these pairs. On the line immediately before the first hole the crossing count is even. At most one rectangle can arrive in that column because only one of its squares is present. Thus none arrives. Immediately after the second hole the crossing count is even again and at most one rectangle can leave. None leaves.

Between those two columns every line carries exactly one crossing rectangle. A rectangle must leave the first column along the row where the square survives. In each intact column that it reaches, the other square starts another rectangle continuing towards the second hole. Each such step changes rows. At the second hole the incoming rectangle must reach the surviving square. This determines the entire arrangement between the two bounding lines, including both columns with omissions. If the incoming rectangle would reach the hole there is no arrangement for that pair.

## Colour and distance

Write p and q for the two column numbers in a pair, with p smaller. There are q−p−1 intact columns between them. An even number of row changes brings the last rectangle into the same row as the first. The holes must then be in the same row as one another. An odd number brings the last rectangle into the other row, so the holes must occupy different rows. In the first case q−p is odd and in the second it is even. In either case the row indices plus their respective column numbers have opposite parity. Conversely opposite parity requires exactly the row relationship just derived, so that the forced rectangles fit.

Every rectangle covers one square of each colour. This accounts for the equal numbers of removed squares of each colour in any successful drawing. Equality in the whole drawing, however, cannot replace the comparison within each pair. In D the top square of column three has the same colour as the bottom square of column six. The rectangle arriving at column six would have to occupy the bottom square there. By contrast the first pair in C has opposite colours and so does its second pair. The gap between its paired sections consists of a single intact column.

## Assembling the count

If all the comparisons succeed and the number of holes is even, place the forced rectangles in each paired section. The untouched runs consist of the columns before the first section, those between successive sections and those beyond the last. Fill each of these runs with verticals to obtain a covering. The zero crossing counts at their boundaries mean that one may independently substitute any of their intact coverings. Every possible covering is obtained this way because the paired sections have no other fillings and every remaining rectangle must lie inside one of the runs. Multiply their D values, retaining a factor of one for a run of length zero. With no holes simply take D(n).

This calculation accounts for the two coverings in E. One column remains before the first section, two between the sections and one after the second. The two columns in the middle can take either two horizontal rectangles or two vertical rectangles. In the two other gaps only a vertical is possible. In B the first two holes are adjacent, so that the rectangle along their remaining row joins them directly. In this way the short drawings allow comparison of an adjacent pair, a pair separated by intact columns and several pairs in one drawing. Table 1 collects all six counts from the search.
<!-- end manuscript -->
Archive series · Drawing studies
