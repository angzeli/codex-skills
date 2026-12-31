## Reconstructing the drawings

For stroke i from 0 to 63 add (48(i mod 8), 96 floor(i/8)) to the local controls (0,0), (12,h), (24,h), (36,0). At pose t from 0 to 10 add (3t,2t) to all four and add (t mod 2,0) to the selected mark on each flexing stroke. Number marks from zero. Loft, Nib and Fold use h = 64 and Low uses h = 4. The first sixteen indices flex in Loft, Nib and Low, all indices in Fold. In Silk and Wire the first 32 are high and the rest low. The low group flexes in Silk and the high group in Wire. Select mark 3 except in Nib, which uses mark 1.

## Checking the traversals

Take the two consecutive second differences A and B of the controls, each formed as first minus twice middle plus last in its triple. Split when any absolute component exceeds one. Average adjacent controls repeatedly until one point remains. Read the left edge from the start to this point and the right edge from this point to the end. Visit the left child first. Use exact dyadic coordinates.

Expanding the averages gives child differences (A/4, (A+B)/8) and ((A+B)/8, B/4). Both vertical entries start at −h while horizontal magnitudes are at most two. At depth d the maximum absolute component is therefore h/4^d. Equality at one stops the traversal. A high stroke reaches depth three and a low stroke depth one, including on flexing poses.

## Counting

Initialize entries at pose zero and clear the counters. Process indices in ascending order for each new pose. The scores in [Table 1](caption.md) omit initialization, lookup, storage, vertex shifts and verification. To change the relative charge, multiply the control column by the new price in node units and add rebuilt nodes. This repricing leaves the actual choices of the processor fixed.
