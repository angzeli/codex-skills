## Technical note on counting descriptions

For the counts in [Table 1](caption.md) retain all distinct signed multiplier trials, including both orientations whenever they differ. Work with dimensions at least two. A successful trial fixes four sums and, for every family with nonzero multiplier, every sign in that family. Such a family contributes one way to the trial. For a family of size n with multiplier zero, only the sum S matters. Its factor is the binomial coefficient

C(n,(n+S)/2).

Indeed, a subset of the indicated size specifies exactly the positive entries. The remaining entries are negative. Subsets in different families may be selected independently because the opposite direction uses only the recovered sums. Multiply the four factors and add the products over successful trials. A particular pair of lists cannot recur in two different trials since its sums determine all the multipliers.

Divide this total by two. Every array gives exactly two pairs of lists by the first row argument. Even when all the multipliers vanish, simultaneous reversal acts on the lists without fixing a pair, although it preserves the trial. For Slate there is only one trial and each of its four factors is two. For Linen the orientation with positive A0 contributes two descriptions from the odd rows and the reversed orientation contributes another two. Reed is counted directly.

### A conditional count

Suppose a host stipulates colours for certain cells in column zero and the sign v_0 is fixed in each trial under consideration. Since the background there is positive, multiply each stipulated colour sign by v_0 to obtain its required row sign. Discard a trial on conflict with a forced sign. In a free family delete the specified rows, reduce the target sum by their assigned signs and apply the same binomial formula to the remaining places. Give an impossible residual sum weight zero. Both orientations still describe each retained array. This calculation concerns an additional rule of play. Ratios of counts describe chances only under uniform selection among the relevant distinct arrays.
