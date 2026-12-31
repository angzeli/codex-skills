# Marigold Hall | synthetic computation archive

All entries concern a fictional auditorium editor. Dates are simulation project dates. The table is a deterministic execution ledger. There are no users or hardware observations. File order follows retrieval from a shared notebook.

## R7 / comparison desk / 19 April

Copied output of the enlarged-list replay, sorted by working set. Each line below gives row builds, input bits folded into masks, differing displays. Five rows per frame gave 60, 960, 0. Six gave 72, 1152, 0. Eight gave 96, 1536, 0. The reference column stayed at 1152 contributions in all three. No overflow in these runs. Only the list capacity changed from four to eight. Same identifiers mean exact regeneration from the same zero state, including frame order. A and B were never run at eight. Do not add them as measurements.

## P1 / sealed forecast / 8 April

Question from the display team. Can the number of different auditorium rows touched between redraws predict when deferring work on a packed display index saves mask work? For the scheduled batches of 96 flips we expect sixteen contributions for each distinct row, against 96 contributions for immediate maintenance. Thus at two, four, five, six and eight rows we predict 32, 64, 80, 96 and 128 deferred contributions per frame. We predict a saving through five rows and equality at six. Apply to the first build as delivered. No contingency in this entry for a list that fills up. The forecast is about an abstract counter only. Filed before the first replay or inspection of its output.

## I4 / implementation card / 10 April

Thirty-two horizontal rows of sixteen numbered chairs. Row and chair indices begin at zero. The authoritative grid consists of one Boolean per chair. True means occupied. A second representation, used for display, has one unsigned sixteen-bit word per row. Chair zero occupies the least significant bit. A flip complements a single occupancy flag, even if the previous flip concerned the same chair. Both engines apply that change. Immediate maintenance also XORs the corresponding one-bit constant into the row word. Deferred maintenance leaves words untouched during editing. Only the redraw at frame end observes the index.

The deferred editor keeps a Boolean mark per row, a list with K slots and an overflow flag. On a flip, after changing the grid, skip registration if overflow is already set or the row is marked. Otherwise, if list length equals K, set overflow and return from registration. Else append the row and mark it. On redraw select every auditorium row in ascending order if overflow is set, otherwise visit the list in insertion order. For each selected row start a zero accumulator and OR in the shifted Boolean for every chair in increasing order, including false values. Store the finished word once. Clear marks by walking the retained list, empty it and reset overflow after every redraw. The first build sets K to four.

## Q2 / audit slips / 14 April

First build, cumulative totals after twelve redraws. A saved 768 contributions. B saved 384. C, D and E each incurred 4992 extra. The three identical totals looked like a logging mistake. Cross-check by row builds gave 24 for A, 48 for B and 384 apiece for the rest. The overflow flag appeared on every redraw of C through E and never on A or B. All 96 consecutive flips were applied in each frame. Counts include the final redraw. No warm-up frames.

## G3 / generator listing / 9 April

Trace identifiers A through E select d in (2, 4, 5, 6, 8) respectively. For each independent configuration initialise all grid cells and words to zero and clear bookkeeping. Carry occupancy across the twelve frames f = 0 through 11. For each j = 0 through 95 in order emit one flip at

    row = (7*f + (j mod d)) mod 32
    chair = (floor(j/d) + 3*f) mod 16

No random seed, pruning or cancellation. The two engines consume identical event streams on separate copies. With d = 5 the first row in each frame receives twenty flips and each of the other four receives nineteen. For d = 6 every selected chair is flipped exactly once in that frame. For d = 2 each chair on either selected row is flipped three times. This makes checking final states alone a weak test of how much work was done.

## M6 / counter contract / 7 April

Instrument the immediate XOR site with one increment per execution. In the deferred fold increment once for each chair visited inside the inner loop. A contribution is one application of a single chair's bit to a mask, including an application that leaves the accumulator unchanged. Initialisation, authoritative writes, addressing, shifting, bookkeeping, accumulator zeroing, finished-word stores, drawing and validation earn no separate increments. These sites have different memory behaviour. Equal prices are a modelling convention. A count ratio is neither a throughput ratio nor a lower bound on one. No timer, device model, allocation log or energy record exists.

At each redraw compare both entire arrays of words with a fresh oracle built by summing occupied powers of two from a third grid receiving the same flips. Record one mismatch for the frame if either array differs in any word. Zero mismatches across the ledger. No intermediate read check was promised. The oracle runs outside the counters.

## H5 / incident thread / 15–16 April

“Could five be expensive because ninety-six does not divide evenly among five rows?” Plausible from C alone. But D divides evenly and hits exactly the same ceiling. On inspecting the registration code we found the small list. We scheduled a second pass for the three ceiling traces, enlarging only that buffer. The proposed explanation and the decision to run those traces came after the failure. We did not vary auditorium dimensions. Larger halls might make the fallback more expensive, and vector packing might change the price per contribution.

## S9 / private engineering scratch for methods / 20 April

Optional bookkeeping check. At overflow the fifth distinct row gets no mark. The four existing entries survive until cleanup. Count a mark write whenever a mark is set or cleared, excluding initialisation. No other writes to marks occur. This is a derivable diagnostic, absent from the primary counters. Do not conflate list slots with mark bytes. There is no record of actual memory traffic.

Counterfactual on paper only. If redraws were forced after each half of a 96-flip frame, every half in these traces would still visit all d rows since each cycle has length at most eight. The immediate count would stay fixed. Deferred work would be charged twice. Changing the generator or serving arbitrary reads between flips would require fresh analysis. A renderer accepting only the completed plan can tolerate temporarily stale words. A live editor displaying intermediate masks cannot rely on this protocol unchanged.
