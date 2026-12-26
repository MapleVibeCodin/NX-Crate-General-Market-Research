# Published research tables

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

Each row summarizes five calendar days for one series. Both price indices equal 100 in the first window. The coupon-adjusted index uses daily ratios. Listing counts are medians and sales counts are sums of reported activity. See [methods](METHODOLOGY.md) for details. [Prices from HeneFM](https://henefm.com).

## Separate synthetic tutorial


Each synthetic row represents one fictional series on one UTC date. Prices are in mesos. Blank numeric cells mean unavailable. Zero is an observed value only when explicitly recorded.

| CSV column | Proposed source | Interpretation |
| --- | --- | --- |
| day | asking.day or sold.day | UTC calendar day |
| series | Local label | Fictional in this example. Real item IDs would be mapped separately. |
| median_ask | asking.medianAsk | Daily median asking price |
| hours | asking.hours | Hours covered by asking observations |
| listing_hours | asking.listingHours | Listing exposure, not a count of unique items |
| items_sold | sold.itemsSold | Estimated units sold from reported sales |
| median_sale | sold.medianPrice | Median reported sale price, distinct from asking price |

Join asking and sold observations by item and date, keeping dates from either side. Missing sold rows do not establish zero demand. Where hours are positive, listing_hours / hours is a supply proxy. Flag incomplete coverage before comparing days.

Box membership, rotation dates and re-release dates require independent records. They are absent from the synthetic demo. See the [HeneFM API documentation](https://henefm.com/developers) for the proposed source fields.
