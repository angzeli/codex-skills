# Loose records from the bench spectrometer archive exercise

### M7 · Copy editor's query, 21 June

“Raw” in the export is a subtotal. Each complete input would occupy 32,768 bytes as a flat array without metadata. Eight leaders survive verbatim in either compressed file. Please don't add the raw column again. There was no conventional compressor in this study. All names here refer to invented streams for the simulated mineral reflectance bench. The numbers are detector codes, prior to any conversion to reflectance. A row is a spectrum, not a channel history. The proposed use is to inspect one archived spectrum out of acquisition order while investigating sample changes.

### B3 · Inside cover of build book, 8 June

For every stream generate 64 rows of 256 unsigned two-byte words. Use b = 0,...,7 for blocks and j = 0,...,7 for rows within a block, global index 8b+j. Start each channel c (0 to 255) afresh at 1000 + 17b + c modulo 47, where **only c** takes the remainder. In toggle, odd j gains five codes in channels 0–31 inclusive. In walk the first 8j channels gain five, the rest stay at baseline. In rewrite, increase channels 0–15 by j codes relative to baseline. No noise, seeds or file input. These stylisations stand for alternation between two sample settings, progressive extension of a changed spectral region and repeated editing of one region. They were selected deliberately. Nothing estimates the frequency of such patterns in a collection.

### R9 · Returned worksheet, 15 June

Checked the long side of the table by hand. With a moving reference the walk pays eight changes on each step, or 56 per block. Relative to the first row the successive lists have lengths 8, 16, 24, 32, 40, 48 and 56. Sum 224. At three bytes each the difference amounts to 504 bytes per block. Same number of records in both files. On rewrite the magnitude of a code difference can grow while the charge stays fixed. Sixteen triples seven times gives 112 either way. The XOR values themselves need not have any particular bit density.

### P1 · Dated design slip, sealed 6 June, opened 14 June

Before running the encoder I predict that for the specified eight-row toggle blocks, anchor will save at least one fifth of the entire encoded stream relative to previous, and that the same change will cut the number of records consumed by more than half in a fresh single-row sweep. Both must hold. Count all record headers and leaders, exclude the external directory. Walk and rewrite are challenges for interpretation, with no numerical forecasts. The eight-row restart convention was inherited from the mock reader specification. We haven't searched for a best length.

### C6 · Decoder log annotation, 13 June

Six runs, one per combination, same generated array handed unchanged to both writers within a stream. Read every global index once in ascending order as a separate request. Drop any decoded state before each request. Offsets always accessible. Compared all 16,384 returned words in each run with input, zero differences in all six. Record counter starts at zero per run. Previous consumes 1 through 8 per block sweep, anchor consumes 1 then seven lots of 2. Sum 36 versus 15 per block. Empty lists count. Leaders count. No look-ahead or special answer for unchanged rows. This is a dependency cost under that reader. It says nothing directly about a request served out of retained memory.

### A2 · Format card, 7 June

The only layout switch selects which original row to difference against, j−1 for previous, 0 for anchor. Index zero is always written raw in ascending channel order. For j positive scan all 256 positions in order. For unequal words append a one-byte unsigned position and two bytes of their bitwise XOR. Prefix each list with its length in entries as a two-byte unsigned integer, even if empty. All multibyte fields little endian, no padding, terminator, flags or internal index. Keep a separate vector of byte offsets for all 64 records as you append. The reader knows the layout and dimensions. Load a fresh mutable leader and XOR each stored mask into the specified position, following the dependency path. A direct request for a leader ends after loading it. No charge in stream bytes for the vector or external settings. Their representations were never fixed.

### L4 · Questions after demonstration, 18 June

“Surely any old first spectrum would give the same answer?” In a strict alternation, swapping the two settings throughout just swaps their names. The first row still has three later copies and four opposites. That's different from selecting some unrelated calibration row. We didn't try an external reference, move a boundary in a continuous measured trace or optimise over possible leaders. A block starting with an atypical transient might leave a long tail of similar spectra all paying to differ from it. The fixed grouping is shared between the layouts, but their sensitivity to the first member differs. Even the toggle advantage needs enough positions to change if one cares about a percentage of whole bytes.

### D8 · Export check, 14 June

Read back stream lengths in previous/anchor order. Toggle 9584/7280, walk 5552/9584, rewrite 6896/6896. Subtract 4096 for the leaders and 112 for counts from any length and divide by three to recover the writer's triple total. Toggle has seven transitions per block but only four lists carrying masks under anchor. Difference 3 × 32 × 3 × 8 = 2304 bytes. The spreadsheet percent uses previous as denominator. The run sheet in observations.csv contains aggregate counters, not a sample of repeated timings.

### T5 · Reader developer's margin, undated

An optional diagnostic for a future replay would increment a counter for each individual mask applied to the mutable row, ignoring loads and header reads. No such counter was saved. One writer entry may be applied several times across fresh requests in a chain. In particular, the first walk list in previous is used by seven requests and the last by one. Don't confuse a tally of dependencies with instructions retired. The directory lets anchor skip lists but the next place to read can be far from the leader. Sequential replay with retained state would be a different workload. No clock, hardware, filesystem cache state, block read sizes, energy or seek observations survive. Clearing a decoded array does not flush storage caches.

### S0 · Handover, 22 June

The exercise ended with the six exported lines. Blocks differ in absolute code level to catch accidental use of a different leader. Within a stream the edit pattern is repeated exactly, so the blocks supply a scale check and no independent evidence of generality. Numerical equality here is bitwise recovery of constructed input. Missing channels, dense independent read noise and the cost of storing a practical search index remain outside the exercise. A high density of changes can even make triples more expensive than literal words. The trial writer has no escape to literal form after the leader.
