# Garden plates | loose records from the synthetic cartography workshop

### H / 19 April, atlas desk

The display software wants a class for the anchor of each text label on a garden plan. The lettering itself can hang over an edge. Nobody measured its width. A label belongs to the planted interior if some open disc centred at the anchor is planted throughout. Give a point on the planted set without such a disc the boundary colour, even where two planted pieces touch. Everything outside the set takes the exterior colour. All patches include their edges. We are printing a composite plan in one ink. A separate edition showing individual plot ownership would need a different legend.

### C / plate register, frozen 10 April

The master drawing shades the closed box from (0,0) to (6,4) and the little box from (6,4) to (8,6). Each pair gives lower left and upper right. These are the two input records in order for WHOLE. For CUT feed the following records in this order, read across each line as xmin ymin xmax ymax.

    0 0 2 2
    2 0 4 2
    0 2 2 4
    2 2 4 4
    4 0 6 4
    6 4 8 6

First four pave the western square, fifth fills the rest of the large bed. Last is the same little bed on both plates. Keep every shared edge in both records. File order matters for tracing the optional shortcut. No sorting or spatial index. The coordinate list in observations.csv is the complete query deck, carried unchanged between plates. No scaling, jitter or clipping.

### J / fault slips, 17 April

A contributor tried adding [9,11] by [2,2] as a line of planted edging. At (10,2) there is a closed hit but no north or south. The ordinary mask decoder printed exterior for a boundary point. The strict routine printed boundary. Reject that input in the rectangular contract. This was a separate diagnostic outside the twelve. The result is relevant if importing line art, even art drawn in the same grid.

Another suggestion was to sample the four diagonals a fixed distance away. At the centre of a square of side two a displacement of two along each coordinate misses everything. Even infinitesimal diagonal rays lose their force for sloping sides. Within a box centred at the origin take the union of the portions y >= x/2 and y <= -x/2. All four diagonal directions are present at the origin, yet a sector around positive x remains empty. No polygon import study was run.

### A / design card, 8 April

Choose anchors by hand to exercise the drawing tools. Five in the main bed including a future seam, a four-way junction and the end of a seam against a longer edge. Four on the outline including the contact and a split on the upper edge. Three outside including the two empty neighbourhoods beside the contact. Lock coordinates and reference colours against the original silhouette before exporting the plates. For reference use strict bounds of either master box for interior, their inclusive outlines for boundary, other points exterior. This works here because the sole meeting point has open gaps to northwest and southeast. Check the contact manually. There is no garden inventory or sampling frame behind this deck.

### G / arithmetic copied from the bench, 16 April

Read each method separately. Whole strict agrees twelve times. Cut strict gets two of five interiors and all four boundary and all three exterior sites. Its nine agreements include the troublesome corner contact. Mask gets five plus four plus three on each drawing. Three paired losses for strict when cutting and zero gains. Mask gains three over strict on cut and ties everywhere else. Counting both exports gives three strict errors among twenty-four outputs, which conceals the dependence on the drawing. The second export gives no new sites.

I checked a cheap repair on paper. Declare every multiple hit interior, keeping the usual strict rule otherwise. On cut this recovers join, cross and stem but sacrifices rim and step. On whole it sacrifices step alone. At join and step there are two sheets of paper under the pin in each cut example. Only one pin is surrounded by ink. Counting cannot tell the difference.

### B / signed prediction, 11 April before either run

With deck and outlines locked, my forecast for splitting is exactly three I to B flips under strict, at join, cross and stem, and no other flips. For the directional rule I expect zero changes and full agreement on both. My concern is the upper edge where the seam reaches daylight. A two-hit repair should turn it into an interior. Prediction concerns these plates only. No speed forecast. — M.

### F / implementation ledger, 15 April

For each row and drawing loop through all records with exact integer comparisons. Closed hit means l <= x <= r and b <= y <= t. Count hits. Strict gives I for at least one record with all inequalities strict, B for hits without that success, E for no hit. Independently start word at zero. For each hit allow east when x < r, west when x > l, north when y < t, south when y > b. For every permitted pair on that record OR in NE 1, NW 2, SW 4, SE 8. Read 15 as I, 0 as E, else B. Never combine x from one tile with y from another. Both reports in observations.csv come from complete scans. For labels alone stop on 15 if desired. Charge one visit per tested record including misses and the decisive record. No wall clock observations. Full pass costs two or six visits per query per method. A single pass can accumulate both outputs.

### K / proof sketch on tracing paper, undated

For a finite family of positive closed axis-parallel boxes, draw a small open square around the pin. Choose half-width below every positive distance to any vertical or horizontal supporting line in its corresponding coordinate. Lines through the pin may remain. Within each open quarter the status of every box is constant. A box covering a quarter contains the pin by closure, and its two inward tests select exactly that quarter among its contributions. If all quarters are filled the closed union fills their intervening axes locally too. A missing quarter has vacant points arbitrarily near the pin. Every hit supplies at least one quarter by positive dimensions. Thus no bits means outside. This reasoning tolerates duplicated boxes, overlaps and holes left by the layout. It says nothing about coordinates rounded before classification. A tiny real gap can be lost upon export.

### D / second observer, 16 April

From the cut print I read join as west half plus east half, rim as two southern quarters, step as southwest and northeast. Decimal words 15, 12, 5. Cross has four single quarters. Stem takes two western quarters from separate boxes and the eastern half in one piece. East and bed each lie clear of seams. Gap, north and west never hit. Tip has only the southwest quarter. Side has the western half. No discrepancy with the transcription. This was a second reading of the same plan.

### L / editorial call, 21 April

We can recommend a rule for exact rectangular overlays. Nobody supplied next year's atlas, how the editor chooses anchors, how often boundaries are deliberately used, or which tile exporter will run. A compositor who always picks tile centres could see perfect strict behaviour. One who always centres type on internal joins could see universal disagreement. Retain the distinction between testing the implementation on a worked drawing and establishing the geometric rule. An early exit cannot supply complete hit counts in general.
