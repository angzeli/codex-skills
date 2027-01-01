<!-- manuscript begins -->
# Returning after two steps in a word with prescribed gaps

The two words ABACBACBABACAC and ABACBABACABCAC look fairly similar on paper. Both begin with a short interruption of the sequence of A's and both finish with C. If we lay the words around circles and regard the printed beginnings as marked, we can make a more detailed comparison. The first has two copies of CB in corresponding long spaces between A's. The second has a copy of CB in one long space and a copy of BC in another. In both words there are six places at which a letter is seen again two steps later. One can obtain quite a variety of words in this way while keeping the score at six.

We began with circles drawn with a heavy pencil for A and a lighter one for the remaining letters. In preparing the examples it was convenient to leave room for two light letters wherever two might be needed and to put a small stroke across the unused space wherever only one was wanted. There is a simple question about how much information one loses by rubbing out the light letters. We study it here for a family in which the two sizes of space can be interspersed in any fashion.

## Reading the examples

Write A at a positive number of marked sites around a circle. A gap is the open space from one A to the next in the direction of reading. A short gap holds B or C. A long gap holds BC or CB. These are all the choices allowed. We specify the sizes in advance and give the total numbers of B and C to be used. In taking a step we move by one letter, so that passing through a long gap from A to A takes three steps. Indices are cyclic even when the entire word contains only two letters.

A return is a window of three consecutive letters whose first and last letters agree. We score it at the middle letter. Thus a run of alternating letters can score at every position in it except possibly the ends, and even these positions may score depending on what comes before and after. In particular the beginning of a printed line has no privileged status when we score it. We do retain the position labels in describing different fillings of the circle.

In Table 1 the first two words above occupy rows I and II. We have written down the letters in the short gaps separately because they are easily lost to the eye among the longer groups. In both cases they read BBCC. In the first circle both long gaps follow the first B in that list. In the second circle one follows the first B and the other follows the first C. The orders of the long pairs in the printed examples were chosen to keep the score down after the list had been written.

Consider the first circle in more detail. There are four short gaps, and in each we see A on both sides of a light letter. This accounts for four points. There is a B on either side of the A immediately preceding the second short B. The A between the two short C's also scores. All other A's have different neighbours. Moving one long pair as in the second example leaves the four points from short gaps intact and again gives one further point for each of the two kinds of light letter.

The agreement suggests that the arrangement of the spaces can be discarded once we know what goes into the short ones. We shall treat the circles with the same inventory and numbers of gaps of each kind as interchangeable for purposes of designing low scoring words. This also makes it tempting to use a single representative of each inventory to describe the freedom available to a constructor.

## Filling the long spaces

There is a useful way to read the circle without constantly looking back at the letters already written. Cover everything up to the last letter of a gap. At the next A you can see just enough of the past to continue. If the exposed letter is B, begin the next gap with C to avoid a return. If that gap is long, its second letter is B. Move the cover along and you are looking at B again. You may have passed a whole line of long gaps, yet the same small piece of information is waiting at the edge of the cover.

The same procedure works starting with C. We call the A between neighbouring gaps a join and say that a join is faulty if it scores. A fault at the entrance to a long gap has the effect of changing the exposed letter. Indeed, we now write the exposed letter first in the pair and the other one second. There is no possibility of a return centred on either member of the pair, as one of the outside letters is A and the other is light.

It is useful to stop the cover when we are about to enter another short gap. If we have kept all the joins clean, including this last one, the new short letter has to differ from the starting one. If it has already been written and is the same, the last join will cost a point. We can simply pay this point. There is no advantage in trying to avoid it by introducing a fault earlier in the journey. Doing so will already have cost us as much as we stand to save.

For example, after a short B we can write CB as often as necessary, with an A before each pair. If we meet a short C we cross into it without cost. If we meet a short B we obtain the extra point described above. This is how the first part of row I was obtained. Starting instead at the first short C of row II gives the other orientation in that row. The Technical note records how many choices the procedure leaves when the place at which a fault is paid can be varied.

## The order of the short letters

Suppose for the moment that the entire short list is specified. Read successive entries, including the passage back to the first. For each equality we have just proved that at least one join must score. The journeys between successive entries partition the joins, since a journey includes its terminal entrance and excludes its initial entrance. Their long gaps are separate as well. We may therefore carry out the instructions independently, even if one journey ends exactly where another begins. The minimum score is the length of the list plus its number of cyclic equalities.

This observation also takes care of a rather short list. In row V there is only one entry. Its successor is itself, so the trip right around the circle must incur one fault. The short letter contributes a point of its own. No increase in the number of long gaps can reduce either contribution. Deleting all three long gaps in this example would leave AB, with the two windows ABA and BAB when read cyclically. Both score under our convention.

For an empty list there is no place to set the cover initially by the preceding instructions. Here one can write BC in every gap. The joins all have C on the left and B on the right. The opposite uniform choice works equally well, and once a first pair has been chosen cleanliness forces the same pair at every subsequent position. These two possibilities exhaust the minimum words even for one long gap.

We can now return to the question of what survives erasure. Let t be the number of long gaps and let p and q be the given numbers of B and C respectively after subtracting t from each. We require nonnegative remainders with sum equal to the number s of short gaps. These conditions are necessary because every long pair uses one letter of each kind, and sufficient because we may distribute the remaining letters arbitrarily among the short gaps. We seek the least number of returns over all such distributions and orientations.

Assume first that p is at least q and that s is positive. There are s passages in the short list. Each passage with distinct ends has one C end. Each C can provide at most two such ends, one incoming and one outgoing. Thus at most twice q passages can be clean throughout. At least p minus q passages will have equal ends and will require a point apiece. This argument counts the two directions of travel between entries in a list of length two separately, as it must.

Write BC repeated q times in the short list, followed by the remaining p minus q copies of B. The B and C in this instruction occupy separate short gaps, however many long gaps may intervene. Every C now has B on either side in the list whenever a C is present. The number of changes is exactly twice q, including the closing change when the counts agree. For q zero there are no changes. Fill the long gaps from the cover rule and take any necessary faults at the terminal entrances. This realises the bound. Interchanging the names of the letters deals with the remaining inventories.

Hence the least score is

$$
s + |p-q| = 2\max(p,q).
$$

The formula includes the empty list by the separate argument above. In particular the quantity on the right can be calculated before we know which gaps are long. With the original totals given, the longer groups enter this calculation only through the subtraction used to determine p and q.

## Some consequences for the circles

Row IV illustrates the excess of one kind of letter over the other. A single C among three B's can protect only two passages. It does so wherever we put it. Consequently the six points in that row are unavoidable even with complete erasure of the light letters. Row VII has no C available for a short gap to be followed by a different letter, and every position in the word scores. Row VIII shows how small a circle can already make full use of both ends supplied by a C.

We can also reconsider the opening pair by changing the short list. Row III keeps the spacing of row I and uses the same supply of letters. It saves two points by alternating the four entries. In this case requiring the first two entries to be B would have prevented us from reaching the inventory bound. Thus the examples can look different according to the stage at which one begins to count the points. In drawing them it is convenient to keep the separate short list visible until all the long gaps have been filled.

The method uses no search among completed words. A single trip through the short positions suffices to distribute the letters, and a trip around the gaps starting at a short position suffices to orient the pairs. If there are only long gaps the uniform instruction suffices. The ease with which one layout can be substituted for another owes much to the two allowable orders of the pair. A longer space with additional freedom in its interior would require an account of what happens at those interior letters before the same argument could be used.
<!-- manuscript ends -->
