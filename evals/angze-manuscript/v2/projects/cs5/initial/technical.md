# Technical note on replay and instrumentation

For [Table 1](caption.md) let d take the values 2, 4, 5, 6 and 8 for A through E in order. Start each run with three empty grids, zero words and clear bookkeeping. In frame f from 0 to 11 generate flips j from 0 to 95 in ascending order. Use row (7f + (j mod d)) mod 32 and chair (floor(j/d) + 3f) mod 16. Carry state across frames. Apply every flip to all three grids.

In the eager copy XOR the row word with one shifted left by the chair index. Increment the counter here. In the deferred copy skip registration if overflow is set or the row is marked. Otherwise set overflow if the list is full, leaving existing entries intact. If space remains, append the row and set its mark. A row refused entry receives no mark.

At redraw visit the list in insertion order or, on overflow, visit all rows in ascending order once. Start each word at zero and OR in each shifted Boolean from chair zero to fifteen, incrementing the deferred counter on every iteration. Store the completed word. Clear marks by walking the retained list even after overflow, then empty the list and reset the flag. Marks are written only at insertion and cleanup after initialisation.

The counters exclude shifts as separate operations, addressing, grid writes, bookkeeping, zeroing, final stores, rendering and checks. For each row of the third grid sum two raised to the chair index over occupied chairs. Compare both stored words with this sum at every redraw. Count a frame once if any comparison fails. No checks occur during editing.
