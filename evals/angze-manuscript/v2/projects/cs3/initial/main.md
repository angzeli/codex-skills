<!-- manuscript begins -->
# Faster access to archived spectra with a fixed reference

A bench spectrometer can produce a long succession of very similar spectra. The person reading the archive may have a much shorter succession in mind. A change of sample setting, for instance, might prompt a return to one particular exposure taken much earlier in the run. A reader who knows the location of that exposure in a compressed file may still have considerable work to do before displaying the spectrum. We have developed a variation on a simple difference format for this purpose and examined its operation on three synthetic records of a mineral reflectance bench.

Our starting point was the representation of a single detector code. We wished to preserve the complete unsigned word available at the instrument interface. This would leave a future reader free to change the conversion to reflectance and would also preserve small differences that might help someone follow the operation of the bench itself. We therefore worked throughout with integer arrays, taking a spectrum to be one row of the array and the detector channels to be its columns. All comparisons reported here precede calibration.

## Writing a run

There are 256 channels in our simulated instrument. This number offers a small convenience for writing differences to a file. A single byte can identify any channel, including the last, provided that the first is numbered zero. In contrast, a field giving the number of channels that have changed has to accommodate the possibility that every channel has changed. We allowed two bytes for this field. The same field is present when two spectra agree in every position, in which case the next record can begin immediately after it.

For each change we store the channel number followed by the exclusive OR of the old and new words. This mask occupies two bytes whatever the size of the change. Applying it to the old word gives the new one because each bit that differs is flipped once. Positions absent from the list carry through untouched. The reader can thus operate on a single working copy of a spectrum. There is no table of common masks to learn from the run and no precision setting to communicate to the reader.

The first version of the writer, called previous here, takes the preceding spectrum as the old row. A long sequence of edits in one region of the spectrum can then be recorded quite economically. If the run begins with a literal spectrum, a reader starting there can follow all the subsequent changes. For convenience in opening a run part way through, the specification of our model reader already called for a fresh literal spectrum every eight rows. We retained this convention in developing the second version.

We call the second version anchor. At the beginning of each eight-row block the writer takes a copy of the first spectrum and uses it throughout the block as the old row. Both versions put that first spectrum into the file in full. Each of the seven remaining spectra has its own difference list. Changing the reference leaves the packing of every individual entry intact. We could accordingly use the same procedure for visiting the channels and collecting changes in increasing order of position.

One way to follow the distinction is to imagine a mark made on the first page of a notebook and erased on the second. A running account must mention the erasure. An account of each page relative to a clean sheet can leave the second page blank. Now imagine that the mark stays on every page. The running account has finished with it after one entry, while the separate descriptions must keep mentioning it. A short description depends as much on what the reader already has as on what the page contains.

## Preparing the arrays

We made the arrays in blocks, varying the absolute detector level from one block to the next. The variation gave us a way to expose mistakes in finding the correct literal spectrum. Within a block we used a modest variation of code with channel, repeating after 47 positions. We kept well inside the range of a detector word so that even the largest adjustment could be made without deciding how to treat saturation. The [Technical note](technical.md) gives the complete generation and replay procedure.

The first array, toggle, represents a bench alternating between two settings. In one setting the spectrum has its baseline values. In the other, the first 32 channels have each gained five codes. Each setting occurs four times in the block, with the baseline setting first. This example was of particular interest because an operator might want to keep the original succession of settings together for later inspection. Separating the run into files by setting would have disturbed that order.

We also prepared an array in which the region affected by a change extends progressively across the spectrum. In this walk array a further eight positions gain five codes at each step and retain the gain for the remainder of the block. By the last spectrum the region has reached 56 channels. The third array, rewrite, confines the changes to the same sixteen channels throughout. These gain one code at every step. We used exact patterns so that one could work out by hand which positions should appear in any chosen list.

All three arrays contain eight blocks. We passed each complete array to both versions of the writer and kept a directory of starting positions as the records were appended. This directory belongs to the reading apparatus in the exercise and has no prescribed representation on disk. We measured the length of the concatenated records alone. For comparison, writing out all the words in one array literally would take 32,768 bytes, allowing two bytes per word and no space for identifying information.

## Opening the files

We checked the files by asking for each spectrum in turn and comparing the result at every position with the generating array. There were 16,384 word comparisons for each combination of array and writer. All six files came through this check without a discrepancy. This was useful particularly for the spectra in toggle that returned exactly to the first setting. An empty list for one of these spectra still has to be interpreted with the right copy of the detector words in hand.

Although the check proceeded in increasing order of spectrum number, we discarded the working spectrum after each comparison. The next request therefore began with the directory and the compressed file. We counted a record each time the reader took in a literal spectrum or interpreted a list, including a list containing only the count field. The resulting totals are given alongside the writer's measurements in [Table 1](caption.md). Keeping the counts together made it possible to check both operations from the same run sheet.

For previous, opening the last spectrum in a block involves reading the literal spectrum and all seven lists. Opening the first involves only the literal spectrum. Adding up the requirements of the eight requests gives 36 records, a figure repeated in each block. For anchor the reader opens the literal spectrum on every request and goes directly to one list on each of seven occasions. The corresponding sum is 15. Over the full array the change from 288 to 120 gives a reduction of just over 58 per cent.

This consistency across files makes the record count an attractive guide to the speed of interactive use. A reader can dispense with much of the preparation for displaying a spectrum even when the sequence of samples follows a different pattern from the one anticipated when the file was designed. We would therefore expect a substantial improvement in the responsiveness of an archive workstation for all three kinds of run.

## Accounting for space

We initially inspected the lengths against the literal array size. Even the largest of the six files occupied less than a third of that space. The common contribution of the eight literal spectra was 4,096 bytes. In addition each writer emitted 56 counts taking a further 112 bytes. What remains after subtracting these two contributions is divisible by three in every case, as required by the size of a channel entry. These fixed charges matter when expressing a change in length as a percentage.

The rewrite files both occupied 6,896 bytes. By the end of a block the difference from the first spectrum is seven codes in each of the affected channels, whereas the difference from the previous spectrum is still only one. Both comparisons require sixteen entries. A scheme that gave shorter representations to some masks might distinguish these files. In our format even a mask with a single set bit costs the full two bytes in addition to the position.

The smallest file in the exercise came from writing walk with previous. Its 5,552 bytes reflect the small addition to the affected region at each step. With anchor the same array took 9,584 bytes. At the final step alone the writer had to list all 56 affected positions. Summing the lengths of the seven lists gives 224 entries per block against 56 with previous. This example places a considerable price on the convenience of opening a spectrum directly from the block leader.

For toggle the anchor file came to 7,280 bytes, compared with 9,584 for previous. There are seven changes of setting within a block. Only four of the seven later spectra differ from the leader. We consequently remove three lists' worth of channel entries while retaining their count fields. At 32 entries per such list this saves 288 bytes in each block. Over the run the saving of 2,304 bytes amounts to about 24 per cent of the length produced by previous.

Before running the writer we had recorded a joint prediction for toggle. We expected to save at least 20 per cent of the whole previous stream and to reduce the record tally by more than half on the independent requests. Both expectations were met. We made no corresponding numerical predictions for the two other arrays. They illustrate how differently the space calculation can turn out even with the same reader and the same restart convention.

## Use at the bench

The exercise suggests that a fixed reference would be a useful default for a collection intended for individual inspection. In the alternating run it combines a smaller file with the prospect of quicker access. The frequency with which a setting recurs is particularly easy to anticipate when the operator has programmed a regular sequence. The choice of reference could then be made when the acquisition is set up, before the full array is available for inspection.

There are practical questions left open by our choice of small regular arrays. The changes in successive blocks repeat exactly despite the shift in detector level. There is little here to indicate how frequently unchanged channels would survive independent fluctuations in the detector output. A list containing an entry for every position would itself exceed the length of a literal spectrum. Our writer has no provision for switching back to literal storage in the middle of a block.

We also kept the restart spacing fixed throughout. A longer block would spread the cost of the initial spectrum over more rows and would give the running description more steps to follow on a request near the end. The consequences for space would depend on the intervening edits. For the present eight-row reader the attraction of a fixed reference is that the route back to the original detector codes remains short even at the end of the block.
<!-- manuscript ends -->
