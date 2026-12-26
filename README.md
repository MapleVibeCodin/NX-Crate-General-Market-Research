# MapleStory Classic | NX equipment valuation and liquidity

**Event study of fashion crate retirements · October–December 2026**

Does low entry price predict higher returns after a crate leaves the cash shop? The lowest-priced quarter of equipment underperformed the rest in **three of four rotations**. Grand Launch illustrates why the benchmark matters. The cheapest items gained 44.68% in coupon-adjusted terms, yet trailed the rest of the crate by 86.57 percentage points. In Teddy Bear, the only rotation where cheaper items outperformed, both groups lost value.

[November research report](NOVEMBER.md) · [Equipment data](equipment.csv) · [Market benchmarks](benchmarks.csv) · [Methodology](METHODOLOGY.md) · [Python analysis](replay.py)

## Event study | Returns by entry price

The Selective 5-slot Coupon provides a daily benchmark for the exchange rate between mesos and NX. We divide each item's meso price by the same-day coupon price and multiply by 5,000. This measures how much NX purchasing power the item retained as the exchange rate changed.

For each item, we compare the median adjusted price over the last three days before retirement with the median on days 11–13 afterward. Returns are gross of fees. The spread is the lower quartile’s median return minus the remaining items’ median return, in percentage points.

| Crate | Retirement | Lowest quartile | Remaining items | Spread | Outcomes |
|---|---|---:|---:|---:|---:|
| Founder | Oct 28 | +3.89% | +21.87% | −17.98 pp | 50/50 |
| Grand Launch | Nov 4 | +44.68% | +131.25% | −86.57 pp | 43/48 |
| Halloween | Nov 4 | +60.28% | +102.74% | −42.47 pp | 40/40 |
| Teddy Bear | Nov 18 | −14.67% | −18.90% | +4.23 pp | 49/50 |

**Coverage.** The December 3 dataset contains 238 item–crate pairs. Of 188 eligible historical observations, 182 have measured returns. Six lack follow-up data, potentially biasing results toward more liquid items. The remaining 50 Black Friday entries await follow-up. Two crates retired on November 4, leaving only three distinct event dates.

## Signal evaluation | Trading volume and momentum

Each rule selects five items per crate using information available before retirement. Precision at five measures how many selections subsequently ranked among the five highest observed returns. The second rule subtracts the rank of trade growth from the rank of price momentum within each crate.

| Ranking rule | Founder | Grand Launch | Halloween | Teddy Bear | Overall precision |
|---|---:|---:|---:|---:|---:|
| Trading volume | 2/5 | 1/5 | 1/5 | 1/5 | 25% (5/20) |
| Price momentum less trade growth, by rank | 2/5 | 1/5 | 3/5 | 0/5 | 30% (6/20) |

The second rule gained two hits in Halloween and lost one in Teddy Bear. We explored 16 rules on the same sample, so the single additional hit offers limited evidence of predictive value. A prospective test needs new retirement dates and rules fixed before outcomes are observed.

## November | Bundle valuation and holding periods

Opening a bundle and holding its contents expose the player to different risks. The first depends on the probability-weighted resale value of all possible rewards. The second depends on the price path and liquidity of each item.

- **Bundle valuation.** Estimated gross value exceeded the 35,000 NX cost of 11 Teddy Bear crates on six of 14 fully priced dates. One was the maintenance day, when daily prices may include trades after the sale closed. The calculation requires price coverage for 100% of pull probability and a same-day coupon benchmark.
- **Holding period.** Using November 8–10 as a common entry window, the median return across 50 Teddy Bear items fell from +26.26% on November 15–17 to −3.89% on November 22–24. Of 45 initial gainers, 35 finished below entry. This earlier entry window differs from the retirement study above.

[Full November analysis](NOVEMBER.md) · [Daily bundle estimates](november-bundles.csv) · [Item-level holding returns](november-holds.csv)

## December | Asking prices and market liquidity

[Prices from HeneFM](https://henefm.com/) · [Five-day market summaries](benchmarks.csv)

Each price index sets December 16–20 to 100 and reports December 21–25 relative to that base. The adjusted index uses the median of daily price-to-coupon ratios. Listings are daily medians and reported sales are five-day totals.

| Series | Later ask index | Later coupon-adjusted index | Median listings, earlier → later | Reported sales, earlier → later |
|---|---:|---:|---:|---:|
| Selective 5-slot Coupon | 100.00 | 100.00 | 174 → 147 | 4,007 → 3,069 |
| Mystery Fashion Crate | 76.70 | 72.44 | 25 → 110 | 170 → 1,335 |
| Holiday Mystery Fashion Crate | 515.62 | 501.31 | 123 → 24 | 1,358 → 315 |

The Holiday Mystery Fashion Crate’s coupon-adjusted asking index rose to 501.31 while reported sales fell 76.8%. With median listings down from 123 to 24, the remaining asks provide weak evidence of what sellers could realize. The standard crate showed the reverse pattern as listings and sales expanded. These indices measure crate asking prices, distinct from the resale returns on individual rewards.

## Research agenda

The next study will test whether listing exposure, reported sales and Mystery Palette conversion value improve forecasts across 300+ equips. The current sample lacks a synchronized palette series. Future tests will compare each model with an unchanged-price forecast on later rotations and report forecast error alongside the share of items with observable outcomes.
