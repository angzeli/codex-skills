# Strip drawings

Fictional design notes. The six plans and the adjacent-hole proof are entirely synthetic.

## Notebook Q

Data file data.csv records the number of coverings returned by exhaustive search. The last column counts covered designs, not rotations or assembly order. Every plan has twelve columns. T and B refer to the top and bottom row followed by the column number. A dash is an empty list. The problem treats holes as permanently absent cells and covers every other cell exactly once with a 1 by 2 rectangle, horizontal or vertical. There is no overhang. Top row indices are 0, bottom row indices 1. Colour by parity of row plus column. Columns begin at 1. A drawing is labelled and finite with open ends, width n at least one, at most one hole per column. An empty board segment of width zero has one covering. No random sampling or empirical generalisation.

## Sketch F

Each vertical cut after j columns passes through 0, 1 or 2 horizontal rectangles. Its crossing count has the parity of the number of holes up to j because 2j minus that number counts present cells, each covered internally by pairs or across the cut singly. Even parity alone does not imply zero crossings. Immediately before a hole in odd position in the ordered list there must be zero since the destination column has only one free cell. Immediately after a hole in even position the same holds since the source column has only one free cell. Treat the two end cuts as having zero crossings. Between those holes the count is exactly one. A hole in the last column with no mate cannot export a rectangle. More generally an odd total leaves odd area.

## Margin L

Let an opening hole be in row r at p. Its horizontal leaves in row 1-r. Through each intact intermediate column the outgoing row switches, as the incoming rectangle uses one cell and the other must be covered. With q-p-1 switches the incoming row at the closing hole q must be the row other than the hole. Equivalently the hole rows agree at odd separation and differ at even separation. Equivalently their colours differ. This includes adjacent holes. No crossing choice is available at the unpierced cuts bounding such a pair. Each successful pair has one forced filling from its first through its last column inclusive. Each untouched interval of m columns admits D_m choices, D_0=D_1=1, D_m=D_(m-1)+D_(m-2) for m≥2 by removing either the first vertical or both first horizontals. Multiply over the prefix, intervals between pairs, and suffix. With no holes use one interval of length n. A failed pair precludes a cover. A marked copy of plan D had the same four column numbers as C. Both have two missing cells of each colour. The location of the first impossible match matters more than that total.

## Computer slip E

Select the first uncovered present cell in column order, breaking ties top before bottom. Pair with each uncovered present edge neighbour in turn and recurse. Count one at an empty leaf and zero for a stranded first cell. No pruning by parity, formula, or forced segments. Exact small integers. The two end columns are never neighbours. A proposed cylinder drawing was never run. For a check of the extension one can examine the intact strip of width four. Five open coverings persist, and a vertical in each of the two middle columns with both end rows linked across the join supplies another on the cylinder. No claim about all cylinder counts.

## Filing note J

Drawings were entered in order F, A, E, B, D, C. A second transcript lists A first. The compositor supplied a fixed series heading and archive line around the body, including comment delimiters. Table 1 lives in data.csv. Supply a caption and keep the search account under Appendix A. The target is a constructive criterion, an exact count, and an account of the role of finite checks.
