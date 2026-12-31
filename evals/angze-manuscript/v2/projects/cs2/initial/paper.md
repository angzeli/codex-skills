**Data notice.** All vertices are synthetic planar coordinates in metres. The envelopes of the named outlines have no geographical referent.

<!-- begin paper -->
# A portable change of origin for survey area calculations

## Summary

A parcel can lose its entire reported area when a mapping package transfers it to a distant origin. We tested three outlines at eight positions and compared the original area routine with an exact sum and a local coordinate calculation. The first two calculations returned zero for all three outlines at the largest offsets. The local calculation resolved this difficulty throughout the trial. A simple subtraction at the beginning of the area routine can therefore preserve the survey without changing the way a file is read.

## Choosing a route

Some surveys follow a rectangular boundary. Others have a diagonal return or a recess that gives one part of the parcel much less width than the rest. To represent these differences in a small test file we used a narrow rectangle, a triangle and a six-sided parcel. The names Pier, Sail and Bay identify their shapes on the plotter. The Calculation sheet gives the complete lists of points and a check of each area using the dimensions of the parcel. The three areas differ considerably, from nine square metres for Pier to thirty-three for Bay.

In preparing the files we kept the first point of every outline at the local origin. Each route visits the remaining points in counterclockwise order and closes by returning to the first point. On the printed plans a reader can see where a change in one coordinate might remove a narrow strip of land. A small difference in the last digit of a long coordinate need not look important in a listing of the points. It becomes much easier to appreciate on a drawing that uses only the width and height of the parcel.

To produce the files at different locations, we shifted each vertex east and north by equal distances. The first file uses the original points. The next file moves them by a little over sixteen million metres along each axis. The remaining files use a selection of larger offsets, ending at the fifty-third power of two. The large values let us test a wide range of locations with parcels that can still be checked by hand. The positions were chosen for the arithmetic experiment and have no connection with a map projection.

## Summing the boundary

The software takes successive pairs of points from a closed route. If the first point of a pair has coordinates x and y and the second has coordinates u and v, its contribution to twice the area is xv − yu. Add these contributions and divide by two. A triangular parcel uses three contributions. A route that returns directly to the first point after the fourth uses four. Every point enters twice, once as the end of an edge and once as the start of the next one.

A change of origin has a particularly convenient interpretation in this formula. Moving the origin moves the apex of every triangle used to measure a boundary edge. A strip added along one edge must be taken off along another. In coordinates, subtracting the same numbers a and b from the two axes adds a(y − v) + b(u − x) to each contribution. The differences in y sum to zero round the route, as do the differences in x. Every choice of origin therefore gives the same signed area in exact arithmetic.

The program's ordinary calculation, D in Table 1, loads the points in order. It stores the coordinates as double precision numbers and uses the same precision for each multiplication, subtraction and addition. The program keeps a running total and divides it by two after processing the closing edge. This arrangement is economical because the program need only remember the first point, the previous point and the total while reading a file. There is no preliminary calculation of an average position or a bounding rectangle.

The second calculation, E, uses the same input reader. We transferred the individual contributions from D into a ledger that could add them without loss. A ledger of this kind can be used in a development environment even when a production system has to operate with arithmetic built into the processor. The software group had previously concentrated on the running total because the additions take place along the entire perimeter. A large parcel file might contain thousands of these operations.

## Moving the origin

In the third calculation, L, we read the first point and subtract its coordinates from each point that follows. This puts the first point at zero. Two terms of the boundary formula now vanish, since an edge to or from the origin makes no contribution. The other edges involve numbers on the scale of a parcel. The method requires no guess about the size of the coordinate shift used to prepare the file. The program obtains both numbers for the subtraction from the file itself.

The first point has a practical advantage over the centre of the parcel. It is available as soon as the operator begins reading. A different choice based on a mean position requires information from later points. If the file is on a remote survey recorder the time needed for a second reading may be an important part of the cost of making a map. The results in this Letter use only the first point. We did not benchmark the cost of rereading a file.

## The translated files

Table 1 records the areas in square metres. The first three positions of Bay give the expected value of 33 with every method. The next two give 32 with both the original calculation and the ledger. The remaining three positions give zero with those methods. The local calculation is stable at 33 until the final position, where it rises to 40. The small difference of one square metre at the fourth position is already visible before the much larger changes at the end of the series.

Pier is particularly sensitive to its position. It gives the original value of nine for the first three positions. It falls to eight and then jumps to sixteen before dropping to zero. These values recur with the ledger. The local routine gives nine for the first seven positions of the parcel. At the last position it gives zero. This parcel is the only one with a one-metre dimension and the only one for which the local calculation vanishes.

Sail has a smaller variation than Pier in the middle of the table. The value of fourteen rises to sixteen and remains there for two files. The ordinary routine and the ledger again give the same result throughout. The local routine produces the value twelve at the end of the sequence. By this point an operator following only the original calculation would have seen zero for three successive positions of Sail, as for each of the other outlines.

The common behaviour at the highest offsets is easy to summarize. Every result from the ledger matches the corresponding result from the ordinary routine. This agreement gives an independent confirmation of the loss of area. The local calculation also agrees with the stored reference in every file. At the end of the sequence the reference distinguishes among the three outlines even when the ordinary calculation places them all at zero. This makes the reference useful in checking that the correct file has been loaded.

## A recommendation for the software group

One question in updating a survey program is how much of its workflow the developers should ask the field team to change. A calculation that accepts the files already in the archive will be easier to introduce than a new system of preparing and checking those files. The programs that produce the maps and the programs that store the coordinates may have different maintainers. Changes to a shared record format take coordination and require the archive to retain a way of identifying files written by earlier versions.

The results give a reason to begin with the small change inside the area routine. In the trials a change of origin restores agreement with the reference in all twenty-four files. The ledger can be put aside for this application. It adds complexity and produces exactly the same answers as the original code. This leaves the group free to keep the current reader and to focus its checks on the order in which points reach the calculation.

The software group can also preserve the original file for diagnostic use. An operator can compare the result from the new program against an earlier printout and examine the coordinates where they differ. A zero area might indicate a failure in the original arithmetic or a collapsed parcel in the file. The local calculation gives a convenient way to distinguish those circumstances. A positive result allows a drawing to proceed, while a zero can be sent back for an inspection of the perimeter.

The three routes are deliberately short. They leave open the question of the accuracy of the total along an extended boundary with many turns. They also have only integer dimensions in the survey files and all begin at a corner. Further work could examine survey data with fractional metres and with routes that double back near their point of departure. In the present set the simple local calculation already offers a way to report the area independently of the location at which the survey was stored.
<!-- end paper -->
