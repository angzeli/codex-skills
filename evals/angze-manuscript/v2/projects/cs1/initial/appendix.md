# Appendix A. Cumulative mass and request positions

For the verification used with Table 1, take an integer coordinate x between zero and 32,768 inclusive. Write x as 16a+4b+v, with b and v independently between zero and three inclusive. The a full periods contribute 40a. Within the remaining period there are b complete source cells of width four. These contribute four times the sum of the first b positive integers, or 2b(b+1). The final v units have density b+1. Thus the cumulative mass is

M(x) = 40a + 2b(b+1) + (b+1)v.

For every supplied interval [l,r) the check reads the destination at its supplied position and compares it with M(r)−M(l). For Offset, put the two domain endpoints around the ordered sequence of 1,024 internal boundaries 1+32j with j from zero through 1,023. Number the resulting intervals from zero. For Zigzag take interval 2k modulo 1,025 at position k. Because the modulus is odd, this visits every interval once. The check uses the supplied interval in each slot independently of the order in which the implementation traversed the line.

For the contribution count, a partition with n cells supplies n−1 internal cuts. Another with m bins supplies m−1. If s cuts are in both lists, their union has n+m−2−s members. These split the line into n+m−1−s positive intervals. Within each such interval the source and target indices are constant. At each cut at least one index changes, and neither index ever decreases in spatial order. Hence each interval corresponds to a distinct contributing pair. Rearranging the request records preserves those pairs.
