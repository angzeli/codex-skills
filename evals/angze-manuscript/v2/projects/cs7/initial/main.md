<!-- manuscript begins -->
# Counting associations in a sparse museum catalogue

## The cabinet index

A museum making a short inventory of its teaching models may wish to give some indication of the extent of its descriptive index. The number of models tells us little about the amount of description. The number of catalogue slips can be equally misleading when several departments have supplied notes on the same feature of a model. We studied a procedure for producing a single figure for the index from slips that have already been brought together under each object number.

Consider four drawings of a hinge, each carrying the term “articulated”. If the drawings describe one model, the four slips contribute one association to the index. If a second model has the same feature, its first slip adds another association. A clerk could make a fresh list of terms for each model and add the lengths of the lists. There is no need to keep the lists once the sum is known.

Our simulation of the fictional Alder Room Museum uses a numerical dictionary of terms. The dictionary has considerable space for expansion. A term number can run well into the thousands even when only a few hundred terms are current. For a small cabinet it seems wasteful to keep a separate place in working memory for every number the dictionary might eventually contain. We examined the savings obtainable by allocating parts of this space as the catalogue is read. We also kept an account of how much reading the calculation required.

## Preparing the slips

There are 256 objects, each furnished with five slips. We gave each object four different terms and repeated the first term at the end. This small separation between copies rules out a particularly simple way of discarding redundant material by checking the previous slip. It also makes it possible to verify the total without examining a machine trace. Each object must contribute four, giving 1024 associations from 1280 slips.

To provide some reuse of terms across the cabinet we made 64 groups of objects with a common description within each group. The first 64 objects introduce all the groups in succession. The next 64 repeat the sequence with new object numbers, as do the two remaining sets of 64. We call this the cycle order. The 256 terms are all distinct across groups and each belongs to four objects. A term in first position occurs on eight slips over the course of the calculation.

For a second arrangement we put the objects from the first eight groups at the front of the file, retaining the relative order of the objects moved and also of the objects left behind. This cluster order might arise when a clerk takes out a small portion of the cabinet for separate attention before working through the remainder. We preserved the numbers on the slips throughout. The change therefore involves no rewriting of the descriptions and leaves each object's five slips together.

We allowed 4096 possible term numbers beginning with zero. In the packed dictionary the numbers in use run consecutively from zero through 255. In the spread dictionary each group has the first four numbers of a fresh stretch of 64. A third dictionary called edge assigns eight groups to each of eight stretches, using the first half of each stretch. The names refer only to the dictionaries prepared for the study. The underlying inventory is the same in all three cases.

## Keeping a record of the last owner

The common operation of the two procedures is to leave an object number against a term when the term is counted. We call this number a stamp. An empty stamp has a value outside the range of object numbers. On seeing a slip we inspect the corresponding stamp and count the association if the stamp differs from the present object number. In that case we replace the stamp with the present number. An equal stamp signals that the association has already been included.

An attractive feature of this operation is that we can leave the stamps alone when moving to a new object. All the old numbers will be different from the new one. The reasoning also applies to our second ordering, where a large number can be followed by a smaller one. What matters is that the object just finished will never have to be considered again. A clerk returning to an earlier object after using the same term for another would find the evidence of the earlier entry erased.

Our reference calculation provides space for 512 stamps. It begins with the lowest 512 dictionary numbers and reads the file through, attending only to slips in that range. The next reading deals with the following 512 numbers and uses the same space, cleared in preparation for the new entries. The count carries forward. After eight readings every possible number has had a turn and every slip has had exactly one opportunity to affect the result. Even the packed dictionary gets the full eight readings under this rule.

For the alternative calculation we divided the dictionary into pages with 64 stamps apiece. A directory with 64 places indicates where the pages can be found. Initially all the places are empty. The first slip addressed to a page causes the whole page to be made ready and entered in the directory. Its stamps remain available for the duration of the attempt. We set aside room for eight such pages in addition to the directory. An attempt that gets to the end of the file supplies the answer directly.

If we cannot supply a requested page, we discard the count and release the workspace. We then perform the reference calculation on the entire file. This arrangement lets us use the same program for cabinets whose descriptions are known in advance and for those whose use of the dictionary is uncertain. It puts a limit on the storage devoted to the index even when the first part of a file gives a poor impression of the rest. The [Technical note](technical.md) gives the addressing rules and the accounting conventions.

## Reading the returns

The final column of [Table 1](caption.md) provides the first check on the procedures. Every entry is 1024. This agreement includes the calculations in which we had to make a fresh start. In particular the discarded counts contribute nothing to the index in the two runs with the largest reading totals. We counted the inspection of a slip as one unit of work even when the only action was to pass over it in search of a different range of numbers.

The reference readings amount to 10240 inspections per file. With the packed dictionary we obtained the same figure for the index in 1280 inspections in either order. On this basis the page procedure offers an eightfold speedup for a compact catalogue. It also leaves a substantial part of the provision for stamps unused. The first 64 objects in cycle order have already called for every page that will be required and the remainder of the file can be handled without extending the allocation.

There is a useful distinction between provision and occupation here. In the packed case we opened four pages, making 256 places for stamps. With the directory this amounts to 320 words. For the edge arrangement we opened eight pages and used 576 words in all. Each page in this instance has 32 places that will never receive a number. Both calculations took a single reading. The second was added after the first day's work to see what would happen when we used up the last page available to us.

The spread dictionary gave a less favourable result. The calculation with extra space for all 64 pages completed in a single reading but occupied 4160 words. Only four stamps on each page ever came into use. We made this additional calculation on the second day to check that the numbers themselves presented no difficulty to the addressing procedure. It shows how readily one can recover the speed of the packed arrangement by supplying space.

Under the original allowance the spread calculations required 10281 and 10401 inspections. These figures are quite close to the cost of the reference procedure. The larger overrun amounts to about 1.6 percent of the reference reading. In practical use the penalty for trying pages first therefore looks small enough to take even when the numbering of the terms is unknown. The prospect of doing away with seven readings of the catalogue seems particularly attractive for an index that will be compiled frequently.

## How the attempts ended

Before the runs we had expected both the packed and spread dictionaries to fit. Our reckoning on 10 May was that the 256 terms would take up half the 512 available stamp positions. We had also expected that any abandoned attempt would entail the same amount of wasted reading in the two orders because the frequencies of the terms were unchanged. The first day's results on 14 May led us to look again at the slips just before the request for additional space.

In cycle order the first eight objects in the spread file use eight different pages. After forty slips the next object introduces a new group and with it a ninth page. The request fails on slip 41. In cluster order we can read the descriptions of all 32 objects from the first eight groups before the next group comes up. The refused request comes on slip 161. We include the slip that occasions the request because it must be read to establish which page is wanted.

These extra 120 inspections in the second file come entirely from work done before the reference calculation begins. In particular the second file has precisely as many repeated associations as the first. Bringing descriptions that use the same vocabulary together has allowed more of the calculation to proceed before it has to be thrown away. The greatest number of words in use at any one time is 576 in both cases.

The number of different pages addressed during a complete reading can be obtained directly from our dictionaries. The three figures are four, eight and 64. Once opened, a page remains in the directory even if its last useful slip has long since passed. Thus the calculation will finish directly whenever the number of pages addressed is at most the allowance and must give up when it is greater. With a dictionary in hand this consideration could guide the choice of procedure for a cabinet.

## Application to an index

It would be interesting to arrange the dictionary at the time of preparing the slips so that related descriptions take consecutive numbers. We did no work on the preparation of such an arrangement. In the simulation we were able to supply each version of the dictionary ready for use. Finding out which terms occur in an unfamiliar file by reading it through would itself add 1280 inspections for a cabinet of the size studied here.

The examples are artificial in the uniformity of the descriptions and the regularity with which the groups recur. We have used two orders of one collection and have no estimate of the prevalence of either arrangement in museum practice. The example of the hinge also suggests a possible procedure based on a short list for each individual object. We have no measurements for that procedure. Our reference method has the particular convenience that the amount of space it will use is clear before the cabinet is opened.

For the Alder Room inventory the page calculation gives the correct extent of the index across all the dictionaries considered. Its economy is most conspicuous when the current vocabulary occupies the beginning of the dictionary. The ability to fall back on repeated readings makes it possible to obtain the figure even in the least convenient arrangement of the slips.
<!-- manuscript ends -->
