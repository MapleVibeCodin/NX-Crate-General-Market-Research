# Methods and data fields

## Historical equipment analysis

The December 3 archive aligns each crate to its retirement date (day 0). The early window is days −7 to −5, entry is −3 to −1 and follow-up is +11 to +13. The archive required at least two days and five reported trades per qualifying window. Price equivalents use the same-day benchmark of 5,000 × item mesos / Selective 5-slot Coupon mesos. The gross outcome is 100 × (follow-up median / entry median − 1). A benchmark-relative change can differ from the change in mesos.

The replay sorts entry prices within each crate and takes the lowest quarter rounded down before checking outcome availability. Ties preserve CSV order. It compares medians among known outcomes. Missing outcomes could disproportionately represent illiquid items.

The volume rule takes the five highest entry trade averages. The second rule ranks price momentum and trade growth separately within each crate, subtracts the trade-growth rank from the momentum rank and takes the five highest scores. Ties in each feature receive midpoint ranks. Lower relative volume growth can still mean positive growth.

The replay ranks all eligible entries, then checks for overlap with the five highest known outcomes. Grand Launch and Halloween share a retirement date. All four historical crates informed rule exploration. Black Friday has no scored outcomes here.

## December benchmarks

For each five-day window, take the median daily typical ask and separately the median of daily ask divided by the same-day coupon ask. Divide each measure by its own December 16–20 value and multiply by 100. The median of daily ratios can differ from a ratio of medians. Counts use median daily listings and summed daily spotted sales. Missing prices are never replaced with zero. The source snapshot supports complete observations for both windows. These descriptive summaries cannot establish execution prices or causal effects.

## equipment.csv

Each row represents a crate and equipment name in the December 3 research snapshot. The replay uses the following derived values, rounded to five decimals.

| Column | Meaning |
|---|---|
| crate, retirement, item | Rotation, retirement date and equipment name |
| entry_nx | Entry-window median price in coupon-equivalent NX units |
| momentum_pct | Percentage change in normalized price from early to entry window |
| trade_change_pct | Percentage change in trading activity over those windows |
| mean_trades | Entry-window average reported trades per day |
| return_pct | Gross coupon-adjusted percentage change to follow-up. Blank means unavailable or ungraded. |

## benchmarks.csv

Each row summarizes five calendar days for one series. Both price indices equal 100 in the first window. The coupon-adjusted index uses daily ratios. Listing counts are medians and sales counts are sums of reported activity. [Prices from HeneFM](https://henefm.com).
