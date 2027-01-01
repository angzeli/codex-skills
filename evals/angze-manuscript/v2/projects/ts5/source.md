# Working archive | The odd window puzzle

### F7 / Studio envelope, 16 May

Linen was the card on the studio easel. There is a pencil ring around the square in the first column of the second row. The ring is on the paper grid and indicates the square to watch. The grid contains no colours. We took down the display before making a tile record. No photographs, tally of builds, sampling rule or account of the setter's choice survive. In particular my two fair copies of the card describe the same challenge. I have pencilled a possible filling on the reverse since then. Its second row starts red.

### B2 / Definitions copied from the box, 3 May

Fill a rectangle of h rows and w columns, both positive integers, one red or blue tile per cell. Unlimited supplies. Every contiguous two by two window must contain one or three red tiles. There is no wrapping. The clues give exact red counts for every row in order from the top and every column from the left. Reject wrong list lengths and nonintegral or out of range counts. Rows and columns have permanent addresses. A reflection or exchange of colours counts separately if it produces a different array satisfying the very same card. No distinction between individual red pieces. No additional clues from marks on the paper.

### H4 / Counting slip, 21 May

For each surviving choice of signed coefficients use a factor for each of the four groups of lines. A group of n lines with coefficient zero and required sign sum S contributes choose(n,(n+S)/2). Choose the positions of the positives. A group with nonzero coefficient contributes one after verification. Empty groups have one assignment. Multiply within a choice, add over distinct choices, halve at the end. The pairs of sign lists determine their coefficients uniquely, including coefficients for absent groups when these are computed from actual sums. Each array has exactly two descriptions, since its first column fixes all row signs once the first column sign has been chosen and its first row then fixes the rest. Simultaneous reversal exchanges the descriptions without a fixed point.

An extension only if the host supplies a red or blue sticker in column zero and the column sign there has already been determined within a choice: the sticker fixes that row sign. For a free group replace n by n minus one and subtract the assigned sign from S before taking the binomial. Several specified rows in that column work by the same deletion. Impossible residual sums contribute zero. Test forced rows directly. Use both descriptions or fix the global orientation once. A proportion among arrays is a probability only under a specified uniform draw.

### C9 / Failed shortcut, 6 May

Use red +1 and blue −1. If the red count is k in length l the signed clue is 2k−l. Check equal grand totals and constant absolute signed clues among lines of the same direction and index parity. Call the latter check local shapes in the ledger. Zero based indices always. Pearl fails already on rows 0 and 2. Ochre and Linen agree on the full row list and even on the multiset of column clues. I once thought that moving the two low columns arbitrarily would leave a solvable card. The windows care where those columns land.

### E1 / Algebra sheet, 12 May

Let U0,U1 sum the row signs u by even and odd index and V0,V1 sum column signs v likewise. With the window factor removed as in D3 the signed row clues obey r_i = u_i A_p for p=i mod 2, where A0=V0+V1 and A1=V0−V1. Similarly c_j=v_j B_q for q=j mod 2, with B0=U0+U1 and B1=U0−U1.

For a direct decision with at least two lines each way try either sign of the common magnitude separately for each A and B, zero just once. At most sixteen choices. Invert to V0=(A0+A1)/2, V1=(A0−A1)/2, U0=(B0+B1)/2, U1=(B0−B1)/2. Every sum must be integral with absolute value at most group size and congruent to that size modulo two. For a nonzero coefficient divide each signed clue by it and check that the resulting signs sum to the required value for that group. At zero the clues vanish and one can put positives anywhere in the group to the number prescribed by its sum. These choices are independent because other groups use only the sums. Reinsert the window factor to build. Every possible array yields one of the tried choices and all four checks, so exhaustion proves impossibility. For a single row or column read cells directly from the perpendicular singleton clues and verify the long clue. No windows then.

### A5 / Loose grid, dated 14 May

Linen has signed rows 2,0,2,0 and columns 2,2,−2,2,2,−2. Fix A0 positive by reversal. Then A1=0, V0=V1=1 and both even row signs are positive. Consequently U0=2, so B0+B1=4 and both must be 2. This gives U1=0. Column signs are + + − + + −. Odd rows must take opposite signs. With u1 positive, rows in order are RRBRRB, RBBBBR, RRBRRB, BRRRRB. Recheck second row! Multiplying by alternating + − + − + − gives + − − − + +, hence RBBBRR and BRRRBB for its complement. Use the correction. Swapping those rows changes the ring. On Ochre the same reasoning forces the same coefficients but the column signs + − + − + + have group sums 3 and −1. Equal total fourteen and the same column inventory cannot repair this.

### D3 / Blackboard transcription, 9 May

Each window has product −1. The fixed array d_ij = (−1)^(ij) has exactly one negative per window. Multiplying cellwise gives y with product +1 on each window. The products y_ij y_(i+1)j along a given pair of successive rows are therefore identical across columns. Each next row is a copy or negative of its predecessor. Thus y_ij=u_i v_j, by taking the first row as v and its successive relative signs as u (relative to row zero). Conversely these factors occur twice each in a window so x_ij=d_ij u_i v_j works for every pair of sign lists.

### G6 / Border cards, 19 May

Slate is all half red. All coefficients vanish, all sums vanish, each of the four pairs of lines takes one positive. Sixteen descriptions yield eight arrays. With all clues half red and both dimensions at least two, both dimensions must be multiples of four since each parity group must have even size. This is sufficient too. Reed has only the row RBR. The ledger records deductions, never trial counts. Linen totals fourteen again by columns, four threes and two ones. Keep the low columns in positions three and six (ordinary counting) on the fair copy.
