# Study design

## Define the comparison before measuring returns

Group items by box rotation. Within each rotation, define lower-priced equips as the bottom quarter by median daily reported sale price during the final seven days of availability. Require at least three observed sale days and report how many items this excludes. Record known re-releases separately.

## Compare like periods

For each eligible item, compare the baseline median with the median over days 8–14 after removal. Compute the percentage change as 100 × (later median / baseline median − 1). Give each observed day equal weight. Report the number of days with reported sales and the share of items with insufficient follow-up. Illiquid items may be systematically missing.

The demo illustrates two adjacent weeks only. A full study needs dated box events, enough pre-event observations and complete follow-up windows.

## Test whether the extra variables help

1. Start with a forecast of unchanged price. Also test the prior week's trend alone.
2. Add listing exposure, reported units sold and the gap between median ask and median sale price. Use only data already available at forecast time.
3. Add trailing changes in 5-slot coupon and palette prices. Compare the same eligible items with and without those benchmarks.
4. Train on earlier rotations and evaluate on later ones. Exclude training outcomes that overlap the evaluation window. Compare median absolute percentage error and directional accuracy, reporting the sample size and coverage alongside each result.

If too few independent rotations fit in the available history, report descriptive comparisons only. Shared events can move several prices together, so co-movement alone cannot establish cause.
