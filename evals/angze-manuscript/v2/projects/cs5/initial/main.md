<!-- manuscript begins -->
# Maintaining a packed seating display in Marigold Hall

A seating plan can have a surprisingly long life between appearances on a screen. A simulation may change the state of a chair several times while preparing a single view of an auditorium. The display code needs a compact description of the resulting arrangement and the editing code needs convenient access to individual chairs. We studied the maintenance of a second representation of the plan in a small simulated hall. We report a comparison of two ways to update that representation and describe a practical difficulty encountered in keeping track of changed rows.

## The plan seen by the renderer

Our model has thirty-two rows with sixteen chairs in each row. We number the chairs from zero at one end and assign each chair a place in a sixteen-bit word, starting at the low end of the word. The collection of thirty-two words describes the whole room. This format gives the display routine a row at a time and lets the editor keep its own rectangular array of Boolean values. Each value in the array records whether the corresponding chair is occupied.

Consider a row in which only chairs zero and three are occupied. Its word has value nine. Flipping chair three leaves a word of value one, and flipping it again restores nine. A viewer who sees only the two ends of this sequence cannot tell whether the editor was busy or idle. The distinction matters to a maintenance routine that receives every flip. It also matters to a routine that remembers only where the editor has been, since even a fully restored row may be on its list at redraw.

The simulation starts with an empty room. We group the edits into frames, carrying the room forward from one frame to the next. A frame ends with a request for a complete display. At this point the words must describe the same plan as the array. Between displays the editor consults the array alone. This arrangement permits a short period of disagreement between the two representations without any ambiguity about the result of a flip.

## Building a comparison

The direct implementation maintains agreement continuously. It complements the Boolean at the specified location and uses exclusive OR with a single set bit to change the word. This method needs no record of which chairs were involved in earlier edits. In particular, the second visit to chair three in our example follows precisely the same instructions as the first. At redraw the display words are ready for use.

Our other implementation records the rows that will need attention. On receiving a flip it changes the Boolean and attempts to register the row. A mark prevents a second registration of the same row. At redraw the program reads across each registered row, forming a new word from scratch. Even if the last edit to the row took place near the beginning of the frame, this operation has access to all the information needed to reconstruct its final appearance.

For a compact record of the work we counted contributions to the words. The direct operation contributes one chair bit each time it is called. The reconstruction loop contributes one chair bit on each visit to a chair, including a vacant chair. Each complete row therefore accounts for sixteen contributions. Both routines also write the Boolean array. We omitted those writes from the comparison, along with registration and the work of presenting the finished display. The [Technical note](technical.md) gives the precise accounting convention and the procedure used to generate the edits.

We used twelve frames of ninety-six flips each for a trace. The traces differ in the number of rows visited in a frame. The editor works back and forth among those rows in a fixed cycle, moving on to another chair after each cycle. The starting position shifts between frames so that the routine has to follow changes in the part of the hall in use. The shift can take the editor past the last row, in which case the sequence continues at row zero.

We made the same sequence available to each implementation and maintained a third copy of the room to check the display. The check uses the numerical value of the occupied positions to produce an independent rendering of each row. We checked all rows at every redraw, including those which the registration routine had no occasion to visit. This last precaution matters because the same word can survive several redraws while the activity in the hall moves away from it.

## What the editor did

In the most concentrated trace the editor visits two rows per frame. Each of the two receives forty-eight flips. In a row of sixteen chairs this gives three complete passes. A method based on the final contents of the row can deal with all three passes in a single reconstruction. The direct method faithfully follows each pass. Across the run we counted 384 contributions for reconstruction and 1,152 for direct maintenance.

Extending the cycle to four rows doubles the number of reconstructions. The editor now makes twenty-four visits per row, covering every chair once and half of them a second time. The total for the list method rose to 768. This still leaves room for a considerable amount of extra work before the two totals coincide. Taken together, these runs suggest that the list is an economical way to update a plan during concentrated editing.

The five-row schedule is slightly irregular. The first row takes twenty flips and the others take nineteen apiece. This uneven distribution initially attracted our attention because the contribution count rose to 6,144 in the same run. An incomplete final cycle could conceivably expose a difference in how the programs finish a frame. We therefore looked closely at the schedules on either side of this one.

With six rows the editor visits all sixteen chairs in each of the selected rows exactly once. With eight rows it visits twelve chairs in each. Both cycles end cleanly. In both runs the total for reconstruction was again 6,144. The direct count remained the same throughout the series, and no display differed from the independent rendering. The repeated value for reconstruction prompted a check of the number of rows actually built by the program.

There were 384 row builds in each of the three high-count runs. This number has a simple interpretation in our hall. Twelve displays of thirty-two rows give exactly that many opportunities to build a row if the entire display is reconstructed on every occasion. The log of the list routine recorded an overflow at every one of those displays. There were no such entries for the two shorter cycles.

## A change in storage

The first implementation reserved four places for row numbers. Once those places are in use the routine can still accept further edits to the same rows. A request to register another distinct row sets a flag that directs the display routine to reconstruct the whole hall. The editor can then continue to apply changes without having to preserve any more row numbers. At the end of the frame the list is cleared for reuse.

We repeated the three expensive schedules with eight places reserved for row numbers. The results appear alongside the first series in [Table 1](caption.md). The increase removed all logged overflows. Reconstruction took 960 contributions for five rows, 1,152 for six and 1,536 for eight. The five-row sequence still ended in a partial cycle, yet its total fell below the direct count. The new list made the editor more efficient throughout the repeated series.

There is a useful distinction between the two forms of repetition present in this study. Returning to a row already on the list costs no additional registration slot. Returning to a chair already changed in that row can undo an earlier change. The list takes advantage of the former even when the latter never happens. In the six-row run with the larger list, for example, there are ninety visits after the first registrations within each frame, yet no chair receives a second flip in that frame.

## Expectations for a redraw

Before running the first implementation we had written down a prediction based on the work of forming a row word. If the number of distinct rows in a frame is d, the list method should make 16d contributions and the direct method should make 96. Our expected counts in order of increasing spread were 32, 64, 80, 96 and 128 per frame for the list method. The attraction of this calculation was that it required no information about the order of edits within a frame.

On this reckoning six rows marks the point at which an editor should switch methods. A plan edited over fewer rows should benefit from delaying the update until redraw. A plan edited over more rows should benefit from continuous maintenance. The results with increased storage agree with the calculation for all three schedules we repeated. The two shorter schedules had already given the expected counts in the first series. Combining these observations gives a simple guide to the choice of method across the range of editing patterns considered here.

The original calculation made no allowance for the size of the list. We examined the registration logic after seeing the high totals and decided then which schedules to repeat. The larger allocation is particularly attractive for the five-row case, where it brings the number of row builds down from 384 to sixty. Beyond the available storage the full cost of a redraw depends on the size of the room, even when almost all of its rows have been left alone.

## Use in a simulated auditorium

A display designer also has some freedom over the point at which a frame ends. The work associated with a particular set of flips depends on how many times a completed view is requested along the way. An editor that divides a long sequence into shorter pieces may have to reconstruct a popular row several times. The same sequence processed continuously by the direct routine requires one word change per flip regardless of the division into frames. Our observations concern the particular grouping of edits used in the simulation.

There are further reasons to take care in applying the counts to a working display. The contribution made by an exclusive OR involves access to an existing word. A reconstruction can keep a partially assembled word in a local variable for several operations. The list itself requires attention during editing and after each redraw. We have no measurements of the time spent in these activities. The balance could also change if several chairs were packed in a single machine operation.

For the simulated hall the tests show how a small change to the storage available for registration can extend the useful range of delayed updates. They also illustrate the value of retaining the sequence of edits when comparing two ways of representing the same room. The final plan alone would have given little indication of the difference between the two routines. We expect the number of rows visited between displays to be a useful starting point for selecting a maintenance method in other seating simulations.
<!-- manuscript ends -->
