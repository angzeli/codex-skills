# Alder Room study archive

All names, data and proceedings are invented. This is a deterministic simulation of a catalogue computation. Entries below retain the order in which the sheets were recovered.

## H | Closing memo, 19 May

Our first question came from a cabinet of teaching models at the imaginary Alder Room Museum. How much workspace would it take to report the number of distinct associations between objects and descriptive terms? Four drawings of the same hinge might each have a slip saying “articulated”. For the cabinet index this is one association if all four drawings belong to one model. Another articulated model adds another association. We want the sum over objects of the number of different terms attached to each. No list of the associations has to survive.

The simulation concerns only grouped input. A second appearance of an object after an intervening object can defeat the last-owner rule. For example, feed the same term on objects A, B, A. Three contributions would be reported where two belong. The runs do not price the work of getting slips into object order. No collection was consulted.

## C | Index maker's card, 8 May

The code space is 0 through 4095. Object i, from 0 through 255 inclusive, has group g = i modulo 64. Its term identities are (g,j) in the exact slip sequence j = 0,1,2,3,0. A record is the pair of the original object number and one encoded term. For packed use 4g + j. For edge use 64 floor(g/8) + 4(g modulo 8) + j. For spread use 64g + j. All three assignments are injective on the 256 identities. Numerical holes have no meaning. Only one sixteenth of the possible codes occur. Each identity occurs on four different objects. There are 1280 slips, of which 256 repeat an earlier association.

Cycle traverses objects in increasing i. Cluster takes the subsequence with g below 8 first, then the remaining subsequence, preserving increasing i within each. Never change object numbers. Each file can be rewound. No ancillary index of active terms or occupied regions is handed to either routine.

## J | Accounting query, 17 May

One word holds an object number, empty marker or page reference. Peak counts simultaneously reserved array slots, including unused entries and directory pointers. We charge neither the input nor a constant number of scalar registers including the answer. Ignore allocator overhead. A fixed scan uses a single array of 512 words. The capped trial can reserve 64 + 8 × 64 = 576 words. Both routines were allowed 576, with the fixed block length frozen at 512. Even widening the block to 576 would leave seven blocks short by 64 codes. A complete sweep would still take eight passes. At a hard 512-word allowance the directory leaves seven whole pages. That smaller trial was never run. The exploratory run with room for 64 pages belongs to a different budget.

## B | Sealed prediction, 10 May, before any runs

“I expect one traversal for both packed and spread with eight pages, in either order. We have room for 512 stamps and there are only 256 terms. If we do have to restart, the same terms at the same frequencies should cost us the same wasted reading.” Signed by the fictional designer Nel. Edge was proposed later. The fixed method was already specified to cover the entire declared domain, whether populated or empty.

## F | Instructions beside the simulator, 9 May

Initialise each stamp to −1. On accepting a record for a stamp, compare with its object number. On inequality add one to the answer and overwrite the stamp with the object number. On equality do nothing. Use exact integer arithmetic throughout.

Fixed starts its answer at zero. For b from 0 to 7 clear all 512 slots to −1, then traverse the entire stream. Accept only codes c with floor(c/512) equal to b. Address by c modulo 512. Retain the answer across blocks. No early exit even for empty blocks.

Trial starts with zero answer and 64 null directory entries. For every record compute p = floor(c/64) and offset c modulo 64. If directory entry p is null and fewer than L pages are open, reserve a full 64-word stamp array, initialise it and install its reference. Keep every page until completion or abandonment. Use the indicated stamp. If a new page is needed with L already open, count the read, do no stamp operation on it, abandon the entire answer and free all trial storage including the directory. Invoke fixed from the beginning. No copying or resumption. Never test for overflow simply because the last available page was opened.

## A | Audit ledger, 16 May

Work in the table counts records inspected, including those rejected by the block filter. Each traversal costs 1280. Fixed therefore costs 10240, regardless of layout. The two fixed rows stand for all three encodings at their indicated orders. Zero in their page_limit field denotes no trial. replay_reads includes any fixed work even when called directly. denied_record is one-based and blank if no denial. pages_opened excludes a refused allocation. The total is the sum of both read columns. All final answers agreed with 256 × 4 = 1024.

Separate pencil accounting for anyone interested in memory writes: count each initial null or −1 as one initialisation write, even on reused storage. Directory installations and successful stamp changes are ordinary writes, one each. Ignore releases, scalar changes and input operations for this tally. The fixed routine alone makes 4096 initialisation writes and 1024 changes. No write counter was instrumented. No timing, cache, physical memory or disk measurements exist.

## G | Run slips, 14–15 May

First day, eight-page cap. Packed reached four pages and finished in 1280 reads twice. Spread cycle reached page indices 0 through 7 before asking for index 8 on record 41. Spread cluster asked on 161. Replayed both. Notebook totals 10281 and 10401. Second day added edge as a check on equality at the limit, both orders. Eight pages exactly, 1280 reads. Repeated spread with cap lifted to 64, both orders completed directly with 4160 words each. Direct fixed control checked for every input. No stochastic repetitions. The rows are exact traces summarised by configuration.

## D | Margin discussion, 18 May

In cycle the first eight objects consume forty records. Cluster begins with all four visits to the first eight groups, thirty-two whole objects. Those extra visits raise the cost of giving up by 120 reads without increasing the peak. The fixed portion is identical. This defeats the suggestion that the more expensive restart reveals a higher final count or more repeated slips. The packed and edge runs also have the same repeats. They differ in the number of allocated slots even though the work column agrees.

A page once touched stays open. Thus finishing the trial requires and suffices that the number of different page indices in the whole stream be at most L. The rule says nothing about how soon an excess index appears. Discovering the set by scanning first would itself cost a traversal. Someone suggested renumbering terms before a run. We supplied the three dictionaries for free and have no cost model for creating one. Another suggestion was to keep a small private set per object. No comparison was made. The fixed routine is a deliberately simple control, not a lower bound on all exact algorithms.
