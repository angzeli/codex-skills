## Local classification protocol

Use integer coordinates and closed rectangles with positive width and height. Keep a four-bit accumulator per query, initially zero. In increasing bit order the directions are northeast, northwest, southwest and southeast. East means increasing x and north means increasing y. Visit rectangles in file order, counting every closed hit for [Table 1](caption.md). Reject a rectangle when either coordinate falls outside its inclusive range.

For a hit with horizontal limits l and r and vertical limits b and t, admit east if x < r and west if x > l. Admit north if y < t and south if y > b. Set each bit for which both component directions are admitted by this same hit. Combine contributions by inclusive OR. Decode 15 as I, zero as E and every other value as B. For the comparison keep a separate flag for any hit passing all four strict inequalities. Return I if flagged, otherwise B if there was a hit and E otherwise.

### Replay and optional early exit

On the whole drawing visit the large bed before the little one. On the cut drawing visit the western squares in order of lower left, lower right, upper left and upper right within the western block, then the eastern strip and finally the little bed. The audit always completes both scans. For classification alone one can stop the mask scan on reaching 15. To trace that version, count one visit for every rectangle examined, including misses and the terminating rectangle. Reset the counter for each site. Use the same order even when a tile list could be indexed. A partial nonzero value gives no general stopping certificate while unexamined tiles remain.

For a manual check, place a query at the lower left corner of a single tile. The contribution is 1. Add a second tile ending at that query in both coordinates and the result becomes 5. Duplicate either tile and the value stays fixed. This check catches implementations that use addition to combine tile contributions. A second check places a query halfway along a shared vertical edge away from either endpoint. The left contribution is 6 and the right contribution is 9.
