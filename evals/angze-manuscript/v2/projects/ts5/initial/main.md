<!-- manuscript begins -->
# Where the pale columns go in an odd window board

A puzzle setter working with two colours of square tile has a pleasant way of making a difficult looking display. Start with a rectangle in which every little square of four tiles has an odd number of red tiles. Write the number of reds at the end of each row and at the foot of each column. Take away the tiles and leave the two lists for the next player. It is quite another matter to start with two lists written at a desk and make sure that the player will have a solution. We have been trying out cards for this second way of setting the puzzle.

One of the cards, Linen, has a small ring drawn on it. In the display the player was to watch the second row where it meets the left edge. We were interested in how far one could plan a detail of that kind while still working on paper. A second interest was the freedom to rearrange the column labels to make the printed card look more attractive. Both questions came up on boards small enough to lay out on a single sheet, although there is no natural upper limit to either dimension.

## A pair of cards

Read the six column labels of Linen aloud and the rhythm is quite regular. They are three, three, one, three, three, one. The two ones are the pale columns, each with a single red tile in a height of four. Move the first one a place to the left and the second one two places to the left. Now the labels read three, one, three, one, three, three. We call this card Ochre. Leave the row labels at four, three, four, three, reading downwards. Each card calls for fourteen reds by either reckoning.

It is worth laying out Linen before looking for a rule. Write R for red and B for blue. Put RRBRRB across the top and repeat it in the third row. The four columns that ask for three reds now need one apiece. The two that ask for one also need one apiece. Any two complementary strings with three reds each will finish the accounts. There is still a choice to make about the windows.

Hold a finger on the first tile of the second row. Slide another finger along the join between the two rows. Wherever the upper pair agree, the lower pair must differ. Wherever the upper pair differ, the lower pair must agree. Each step uses the tile you have just put down. By the time you reach the far edge, the whole row has grown out of the one tile under your finger.

Starting on red gives RBBBRR. Put BRRRBB in the last row. The join in the middle repeats the first join upside down, and complementing the lower string at the last join preserves the rule because two tiles change in each window. This gives a red tile at the ring in our working layout. In planning a display it seems reasonable to count on that red start once the two full copies of the top string are in place. Our fair copies of the card agree on all the numbers.

## Other sizes on the sheet

We kept three smaller examples with the pair, collected in [Table 1](caption.md). The smallest is a line of three tiles. A column of height one announces its colour directly, and Reed reads RBR. Any such line can be settled by reading off the singleton clues and checking the remaining total. A vertical line works in the same way, even down to a board of one cell. We take both dimensions to be positive and use ordinary edges throughout. Only windows of two adjacent rows and two adjacent columns count.

The square cards use four rows. On Slate each line is to have two reds. It is tempting to start with a checkerboard for such a card. Each little square would then have two reds as well, which is precisely what the setter has forbidden. Pearl retains the column labels of Slate and puts three, two, two, one down the side. The sum remains eight. The first and third rows now ask for amounts that are surprisingly difficult to reconcile.

To see the difficulty, follow the finger rule twice. The second row reverses the agreement or disagreement of every neighbouring pair in the first. The third restores every one of those relations. A string with specified relations between neighbours has only two forms, each the complement of the other. Hence the first and third rows are alike or complementary. With three red tiles in the first there must be three or one in the third. This disposes of Pearl without using a column label.

The observation extends along the board in steps of two, and down the board if we turn the paper. Label positions from zero at the top and at the left. Within the even rows all counts have the same distance from half the width. The odd rows have their own common distance. The two families of columns obey corresponding restrictions. This makes a useful first inspection of a card, especially when there are many repeated labels. The two rectangular cards both survive it.

## Counting the freedom in a square

For bookkeeping give red the sign +1 and blue the sign −1. The signed sum along a line of length l with k reds is 2k−l. In these units Slate asks for zero everywhere. A convenient background for a display has blue at the intersections of odd rows with odd columns and red everywhere else. Every little square contains one blue. Changing the colours along a whole row or a whole column leaves the odd rule intact, since an affected window has two of its signs reversed.

On Slate we can choose one of the two even rows and one of the two odd rows to reverse. Do the same with the columns. After the column changes the contributions of the even columns cancel in each row and so do the contributions of the odd columns. The row changes ensure cancellation down the columns by the same argument. There are sixteen ways to give these instructions. Replacing all four choices by their partners gives the same display, as each tile has then undergone two additional sign changes modulo two.

This accounts for the eight arrangements in the table. We count an arrangement by the colours at its fixed addresses. Turning the paper can produce a second solution even when a player would regard the two pictures as much the same. Tiles of a given colour are interchangeable. The [Technical note](technical.md) describes how we count when more than two lines are available in a family, and what to do with a colour supplied as an additional clue.

## Reading back the changes

The background also gives a way of recovering the instructions from a finished display. Its sign at row i and column j is d_ij = (−1)^(ij). Multiply the finished signs by these background signs. The resulting rectangle has product +1 on every window because the original product and the background product were both −1. Along any two adjacent rows the product of the two entries in a column therefore stays the same as we move one column to the right. Each row of the new rectangle is equal or opposite to the preceding row.

Take the first of these rows as a list of column signs v_j. Record as u_i the sign relating row i to that first row. Thus the original colour signs have the form

x_ij = u_i v_j (−1)^(ij).

The argument also explains the double count on Slate. Either choice for the initial row sign fixes the whole column list from the first row of the transformed rectangle. That list fixes every row sign. The two descriptions differ by reversing every sign in both lists.

Return now to the six columns of Linen. Write V0 and V1 for the sums of the v signs in even and odd columns respectively. In an even row the signed total is the row sign times V0+V1. In an odd row it is the row sign times V0−V1. The two signed totals on the card are two and zero. Choose the orientation of the lists to make V0+V1 positive. It follows that V0 and V1 are both one and both even row signs are positive.

Write U0 and U1 for the corresponding sums of row signs. The two column multipliers U0+U1 and U0−U1 have magnitude two from the column labels. Together they add to twice U0, which is four. Both are therefore positive two and U1 is zero. Reading the column signs directly from the signs of the column totals gives +, +, −, +, +, −. Each family indeed sums to one. For Ochre the calculation up to the reading of those signs is identical. Its list begins with four alternating signs and ends with two positives. The even columns give three and the odd columns give minus one. This contradicts the sums required by the rows.

## A rule for preparing cards

The same calculation can be made for any board with at least two rows and two columns. First check that there is one integer label for each line between zero and its length inclusive, that the totals agree and that the common distances described above exist. Use signed totals throughout the remaining work. Call the even and odd row multipliers A0 and A1 and the even and odd column multipliers B0 and B1. Each has magnitude given by the absolute signed total in its family. Try both signs of each magnitude, taking a single choice at zero.

For each trial recover the column sums by taking half the sum and half the difference of A0 and A1, in that order, with the even coefficient first in the subtraction. Recover the row sums in the same order from B0 and B1. A family of n signs can give a sum S only if S is an integer between −n and n and has the parity of n. Discard trials failing these checks.

Divide each signed label by its multiplier where possible. These quotients give the signs to use and must add up within each family to the sum just recovered for it. Where the multiplier vanishes take (n+S)/2 positive signs and fill the remaining places with negatives. With all four lists in hand use the background formula to lay the tiles. It gives the required line totals because the sums used in the multipliers have been realised. The background and whole line changes guarantee the window condition. Conversely the recovery of the lists from a display shows that a successful trial must occur whenever a display exists.

There are at most sixteen trials even for a large sheet. For a setter this means that an awkward card can be checked with four small columns of figures before any tiles are fetched. The two pale columns in our example illustrate how much can turn on a detail of the printing. Simply bringing them both into odd positions leaves all the ordinary accounts in order and makes the display impossible.
<!-- manuscript ends -->
