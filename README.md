# MapleStory Classic | NX equipment valuation and liquidity

**Event study of fashion crate retirements · October–December 2026**

Does low entry price predict higher returns after a crate leaves the cash shop? The lowest-priced quarter of equipment underperformed the rest in **three of four rotations**. Grand Launch illustrates why the benchmark matters. The cheapest items gained 44.68% in coupon-adjusted terms, yet trailed the rest of the crate by 86.57 percentage points. In Teddy Bear, the only rotation where cheaper items outperformed, both groups lost value.

[November research report](NOVEMBER.md) · [Equipment data](equipment.csv) · [Market benchmarks](benchmarks.csv) · [Methodology](METHODOLOGY.md) · [Python analysis](replay.py)

## Research objective

Which lower-priced NX equips are worth holding after a crate leaves rotation, and for how long? Across 300+ equips, we aim to estimate **7-, 14- and 30-day coupon-adjusted returns** and the likelihood of observing enough sales to support each valuation. We will extend the study to 60 and 90 days as follow-up data accumulate.

The central question is whether an item retains value because players want to wear it, because fewer copies remain available, or because it can be exchanged for stamps. We will test which of these signals improves forecasts beyond the item’s price and trading history.

[Proposed variables and validation plan](#research-agenda)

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

### What drives resale value?

The proposed study follows each item from release through retirement, residual crate openings and possible reissue. The table distinguishes the economic questions from the measurements we plan to test. The published studies above cover only part of this design.

| Variable group | Measures to test | Research question |
|---|---|---|
| NX purchasing power | Selective 5-slot Coupon price, daily changes, promotional discounts and item-to-coupon price ratios | Does an item gain value relative to NX when its meso price rises? |
| Market conditions | Broad equipment price index, market-wide listings, open shops, reported sales and meso turnover | How much of a return reflects market-wide price changes or changes in trading activity? |
| Crate economics | Single and bundle costs, resale prices, pull probabilities, reward count, probability-weighted expected value and gap to bundle cost | When does opening a crate offer more expected value than selling coupons? |
| New supply and scarcity | Sale duration, estimated opening scenarios, rarity, days since release or removal, residual opening window, reissue frequency and overlapping rotations | How long does new supply affect prices, and how quickly do prices recover after a supply shock? |
| Available inventory | Listed quantities, listing hours per observed hour, active seller counts, price concentration, new listings and withdrawals | Is visible supply declining consistently, or did listings briefly disappear? |
| Demand and turnover | Reported units sold, sale frequency, days with sales, sales per seller, units sold per listing hour and volume growth | Is demand keeping pace with supply? How does volume change as prices move? |
| Cosmetic demand and substitutes | Wearer observations, equipment slot, weapon compatibility, competing items, outfit sets, visual themes and popularity in other markets | Do players continue to wear an item when similar rewards become available? |
| Consumption and conversion | Binding and stamp eligibility, Mystery Palette prices, alternative stamp rewards, exchange costs and resale fees | How much of the value of a low-demand equip can conversion explain? |
| Price formation and liquidity | Lowest, median and highest asks, reported sale price distribution, ask-to-sale gap, seller concentration and time between sales | Can reported sales support the quoted valuation, especially in thin markets? |
| Price dynamics | Trailing returns, momentum, volatility, drawdown, recovery time, mean reversion and divergence between price and volume | Which early gains persist after retirement, and which reverse? |
| Calendar and game events | Weekdays, holidays, seasonal themes, patches, cash-shop promotions, competing releases and changes to exchange rules | Do the same signals behave differently around events or changes in game mechanics? |

### Valuing lower-demand equipment

For an eligible equip that yields one stamp, a five-stamp palette exchange implies a **conversion value per equip** of one-fifth of net palette proceeds, less per-item conversion costs. At a hypothetical 330,000-meso sale and a 3% fee, that is 64,020 mesos before additional costs. We will track the gap between this estimate and the item's reported sale price to test whether conversion helps explain downside risk. Eligibility, trading restrictions and the time required to sell a palette can all weaken that relationship.

A synchronized palette history is still missing. Actual crate openings, binding and redemptions are also unobserved. We will label estimates of those flows as scenarios. Listing withdrawals alone cannot establish that an item sold or left circulation. Price and volume correlations can suggest demand sensitivity, but estimating price elasticity requires a way to separate demand changes from supply shocks.

### How we will evaluate the forecasts

1. **Define the cohort before observing returns.** Rank items by entry price within each rotation. Track the lowest quartile separately and compare it with the rest of the crate and the broader market.
2. **Measure returns and liquidity together.** Report gross and fee-adjusted changes in mesos and coupon-equivalent NX. Estimate the probability of meeting a minimum sales threshold and disclose missing outcomes. A day without a reported sale does not establish a zero price.
3. **Test the contribution of each variable group.** Start with unchanged-price and recent-momentum forecasts. Add supply, demand, conversion and event variables in stages. Compare forecast errors on the same items and dates, and report any loss of coverage.
4. **Validate on later rotations.** Use only information available on the forecast date. Keep crates retiring together in the same test group and exclude overlapping training outcomes. Report median absolute forecast error in percentage points, directional accuracy, top-five precision and the share of items with measurable returns.

A variable earns a place in the model if it improves forecasts across later rotations at a practical collection cost. The aim is to identify the smallest useful set of indicators and document where the evidence remains too sparse to support a forecast.
