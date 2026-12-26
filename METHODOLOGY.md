# Historical replay and proposed follow-up

## Historical equipment analysis

The December 3 archive aligns each crate to its retirement date (day 0). The early window is days −7 to −5, entry is −3 to −1 and follow-up is +11 to +13. The archive required at least two days and five reported trades per qualifying window. Price equivalents use the same-day benchmark of 5,000 × item mesos / Selective 5-slot Coupon mesos. The gross outcome is 100 × (follow-up median / entry median − 1). A benchmark-relative change can differ from the change in mesos.

The replay sorts entry prices within each crate and takes the lowest quarter rounded down before checking outcome availability. Ties preserve CSV order. It compares medians among known outcomes. Missing outcomes could disproportionately represent illiquid items.

The volume rule takes the five highest entry trade averages. The second rule ranks price momentum and trade growth separately within each crate, subtracts the trade-growth rank from the momentum rank and takes the five highest scores. Ties in each feature receive midpoint ranks. Lower relative volume growth can still mean positive growth.

The replay ranks all eligible entries, then checks for overlap with the five highest known outcomes. Grand Launch and Halloween share a retirement date. All four historical crates informed rule exploration. Black Friday has no scored outcomes here.

## December benchmarks

For each five-day window, take the median daily typical ask and separately the median of daily ask divided by the same-day coupon ask. Divide each measure by its own December 16–20 value and multiply by 100. The median of daily ratios can differ from a ratio of medians. Counts use median daily listings and summed daily spotted sales. Missing prices are never replaced with zero. The source snapshot supports complete observations for both windows. These descriptive summaries cannot establish execution prices or causal effects.

## Proposed follow-up


## Define the comparison before measuring returns

Group items by box rotation. Within each rotation, define lower-priced equips as the bottom quarter by median daily reported sale price during the final seven days of availability. Require at least three observed sale days and report how many items this excludes. Record known re-releases separately.

## Compare like periods

For each eligible item, compare the baseline median with the median over days 8–14 after removal. Compute the percentage change as 100 × (later median / baseline median − 1). Give each observed day equal weight. Report the number of days with reported sales and the share of items with insufficient follow-up. Illiquid items may be systematically missing.

A full study needs dated box events, enough pre-event observations and complete follow-up windows.

## Test whether the extra variables help

1. Start with a forecast of unchanged price. Also test the prior week's trend alone.
2. Add listing exposure, reported units sold and the gap between median ask and median sale price. Use only data already available at forecast time.
3. Add trailing changes in 5-slot coupon and palette prices. Compare the same eligible items with and without those benchmarks.
4. Train on earlier rotations and evaluate on later ones. Exclude training outcomes that overlap the evaluation window. Compare median absolute percentage error and directional accuracy, reporting the sample size and coverage alongside each result.

If too few independent rotations fit in the available history, report descriptive comparisons only. Shared events can move several prices together, so co-movement alone cannot establish cause.
