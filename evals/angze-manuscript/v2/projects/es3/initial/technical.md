# Technical note | From crests to assembly contrasts

## Reduction and retention

For each release let x(j) denote the positive tip excursion from the settled zero at crest j, with the first free positive crest indexed zero. The logger computed

d = ln[x(0)/x(10)] / 10.

This endpoint statistic also equals the arithmetic mean of ten successive log ratios by cancellation of the intermediate heights. It requires no exponential fit. A Table 1 cell is the nearest integer to 1000 times the average of two such d values. Exponentiating −10 times that average gives the geometric mean of the two final fractions before rounding. The logger retained the integer and acceptance flags only. A cell can differ from its unrounded value by half a unit, so subtraction across four cells can move a contrast by up to two units.

The starting band was 60 ± 2 micrometres. Hook return, shelf contact, a missed crest or a start outside the band would invalidate a release. A discrepancy greater than 0.002 between decrements would invalidate a pair. All 32 pairs passed on the first attempt. The check step tests static scale only.

## Schedule register

Read from left to right in order of acquisition. Each code includes both releases.

| Sequence | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| 1 | NS | NO | WS | WO |
| 2 | NO | NS | WO | WS |
| 3 | WS | WO | NS | NO |
| 4 | WO | WS | NO | NS |

The only cursor card covers H at the near stop. In acquisition order the first near setting gave 96 ms on each release and the second 102 ms on each release, from crest zero through crest ten. The uncertainty bound is 1 ms per span. No time series survives.

## Scatter

We used the displayed integers for all comparisons. For each column difference or difference of differences, we calculated the sample standard deviation s across the eight rows with divisor seven. The reported limits are the mean plus or minus 2.365 s/√8, taking the assembly contrasts as independent draws from an approximately normal population of comparable builds. The primary contrasts sum to 68 and their squared values sum to 696. The intervals are pointwise and make no separate allowance for rounding or systematic effects of the shared apparatus.
