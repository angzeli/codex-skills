# Technical note on the number of exceptional boards

Suppose both the length n and the number k of counters are prescribed. We can count how many different choices for the missing board permit an increase of four steps for at least one pair of ends. Each missing board earns at most one mark in this count. Mirror images count separately if their strings differ.

In the graph of disjoint slides described in the Letter, consider a pair of consecutive transition indices i and i+1. Every transition outside the window from i−1 to i+2 is a common neighbour. Inside that window the only possible way to connect the pair without a common neighbour is to have both outer indices. The path then visits i+2 followed by i−1. Losing either outer index isolates at least one member of the pair. All other pairs of distinct indices are already joined if their difference exceeds one.

Consequently the pattern to count is a block of exactly four consecutive transitions with no others anywhere on the line. For sufficiency take the two neighbours of the missing board obtained at the middle transitions, as in case c of [Table 1](caption.md). Each has only its own slide in its outward set. The ordinary distance is two and the route argument gives six after deletion.

There are five runs with lengths a, 1, 1, 1 and b in order. If the first run contains counters, precisely two sites are empty and a+b=k−1. Positive choices give k−2 strings for k at least three. If the first run is empty of counters, precisely two counters are required and the count is n−k−2 for at least three empty sites. The count is zero outside these two regimes. At six sites with four counters we get two strings, 101011 and 110101. The latter also occurs in case i, where the specified journey does not realise the maximum.
