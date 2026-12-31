# Loose records for the circle Letter

### L7 | Fair copy ledger, 18 May

Keep the eight rows in observations.csv. I and II were drawn as a pair. A redistribution of the two double spaces from one B-to-B stretch to the two like-ended stretches changes the number of ways to do best. I counted three on I and four on II. Their displayed scores are both six. III was redrawn on I's marks with the second and third single letters exchanged, to check a remark about the supply of ink. Four points now. Do not confuse exchanging the letters with moving a space.

The printed witnesses are fair copies made from the rule, including the choice to defer a necessary fault to the very last opportunity. No trial series survives. Early pencil work consisted of trying arrangements while looking at the previous drawing. We never set up blind draws, tallied attempts or wrote down a stopping rule. The last column was derived on paper. Even the order of examples has been changed since the sketches.

### P2 | Card from the proof folder, undated

Imagine sliding an opaque cover along behind the writing hand. Keep the final light letter just visible. Suppose B shows. A clean entrance across A requires C. In a double space the pen then has to write B again, leaving precisely the old information visible. By induction any uninterrupted chain of clean entrances to doubles preserves the starting letter. A scoring entrance writes B then C instead, reversing the information. Exchange names throughout if C shows. Thus an odd number of bad entrances to doubles switches what shows, an even number preserves it.

At the final A before a single, cleanliness demands the opposite of what shows. A bad final A demands the same. In consequence a stretch from one single to the next has an odd number of scoring joins exactly for identical endpoints. Include the very last join. This parity check resolved my worry about putting the bad entrance in the middle instead of at the end.

### D1 | Definitions agreed 3 May

One positive number of gaps, each preceded by one A. Label positions in reading order clockwise, no equivalences by rotation, reversal or letter exchange. Gap lengths given in their cyclic positions. A single has length one and is either B or C, a double has length two and uses both in either order. No other A allowed. Count windows by centre modulo the word length, one per position even when the two outside indices coincide. A return means the outside symbols are equal. It need not be an isolated occurrence. A naked circle of A's falls outside the convention.

Basic design question from the first sheet. Given counts b,c of light letters and the entire gap pattern, how small can the count of returns be, and how can we write a minimiser directly? Secondary problem from the pencil sheets fixes all singles in their individual places, leaving only the orientations to choose. We have no general prescription here for a subset of pinned positions with arbitrary constraints on doubles.

### N9 | Marginal check after typesetting

A stretch with d doubles has d+1 joins. The vector of bad-join indicators determines the writing uniquely given its starting single. At each join copy the exposed symbol for a one and complement it for a zero, then complement again inside a double. The final forced symbol has to agree with the given single. Conversely the writing recovers the vector. By P2 unlike ends allow exactly one all-clean writing, like ends allow exactly d+1 writings with one bad join. No other vector is minimal. Multiply these factors, one per stretch, because only fixed letters are shared. This counts orientations at the constrained optimum. Summing these products indiscriminately over permutations would include suboptimal scores when only the inventory is given.

### S3 | Back of a drawing, 6 May

Inside a double neither centre can contribute. The outside letters there are an A and a non-A. Inside a single the two neighbours are A, so one point is certain per single. Remaining centres are precisely the joins. Cut at singles if there are any. Each journey excludes the A preceding the starting single and includes that preceding the destination. Nothing gets counted twice even when the destination starts the next journey. For a specified cyclic single list with e equal successive entries the total is at least s+e for s singles. Attain it by making every double entrance clean and letting the final join take whatever score it must. Empty chains of doubles require no special treatment.

### C8 | Correction to the first conjecture, 14 May

I had attributed the improvement on III to some cleverer orientation of its pairs. Impossible. On BBCC one point between the B's and another between the C's survive every orientation. On BCBC neither is needed. Same inventory and same places for the pairs. With counts alone one can always rearrange singles, but the count of good writings for a particular order depends also on where the doubles sit. Moving them from a like-ended stretch to an unlike-ended one can even waste all the extra choices. No frequency interpretation follows from having more choices.

### B4 | End cases, copied twice in the notebook

Only one single? Its cyclic successor is the same occurrence. There is one compulsory scoring A, freely placed among all t+1 joins if there are t doubles. The score is two counting the single. With t zero the word AB gives ABA and BAB. With no singles at all, t must be positive. All BC makes zero, as does all CB. A clean join forces the next pair to repeat the previous order, so precisely these two labelled completions work. An empty product of stretch factors would miss the initial choice. With two opposite singles and no doubles, ABAC scores twice, once at each single. Both passages change even though they use the same two entries.

### M5 | General bound, 9 May

Reserve one B and one C per double. Put p=b−t and q=c−t. Reject negative remainders or a sum different from s. Otherwise any list with those multiplicities fits and doubles can be filled separately. For p≥q and s positive, every change of single symbol touches one of the q minority occurrences. Each occurrence offers two incidences so at most 2q changes, leaving at least s−2q=p−q equalities on the circle. Put down q repetitions of B,C in the single positions alone and append the excess B's. All C incidences are used, including the last one at closure in the tied case. For q zero simply use B throughout. Reverse roles if needed. S3 now gives s+|p−q| or twice the larger remainder, also zero for B4's uniform pairs. Two linear passes given the marks suffice. The proof uses no distribution on words.

### T6 | Column reminders for the compositor

Read each word from the A of the first listed single, or a designated A for VI. The colon list follows singles in order and gives intervening double counts, including the wrap. VI instead records total doubles. Inside counts light centres. Add at_A for total. Free releases the singles subject to the supply, fixed keeps them all. Both preserve lengths. IV has two equal stretches with zero and one doubles and therefore two best writings. VII has three equalities but no choices. V has three doubles and four possible fault sites. These double counts describe positions, never runs of identical letters.
