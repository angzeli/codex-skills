# Technical note on reproducing the readings

## File construction

Use object numbers i from 0 to 255 and let g be the remainder on dividing i by 64. Emit pairs (i,c) for j in the sequence 0, 1, 2, 3, 0. Compute c as 4g + j for packed, 64g + j for spread and 64 floor(g/8) + 4(g modulo 8) + j for edge. For cycle take increasing i. For cluster traverse increasing i twice during construction, emitting only groups below eight on the first traversal and the others on the second. File construction is outside the counters.

## Addressing and release

Begin each calculation with a zero answer. In fixed pass b, for b from zero through seven, initialise 512 entries to −1. If floor(c/512) equals b, use entry c modulo 512. Maintain one answer across passes. For a trial initialise 64 pointers to null. Use directory index floor(c/64) and entry c modulo 64. Initialise each new page to −1 throughout before use. For either routine change a stamp only on inequality, incrementing the answer once per change.

Increment the appropriate read counter before any filter or allocation check. At a missing page with the allowed number already open, release pages and directory and begin fixed with zero answer, retaining the read counters. For [Table 1](caption.md) count one word per pointer or stamp, including untouched slots. Exclude file storage, allocator metadata and constant scalar state. The standard ceiling is 576 words for either routine. Fixed reserves 512 of these. The larger trial permits 4160.

## A separate write account

For a manual check count each initial null and each initial −1 as a write, including every clearing of reused storage. Count each pointer installation once and each actual stamp change once. Ignore release and scalar arithmetic. Thus direct fixed incurs 4096 initialisations and 1024 further writes. These counts can be reconstructed without a write trace. The simulation recorded neither elapsed time nor physical memory traffic.
