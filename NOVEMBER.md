# November 2026 · When did NX crates pay off?

**Teddy Bear’s rebound was short-lived for most equips.** Of 50 items, 45 gained against the coupon benchmark by days 11–13. Only 10 were still ahead by days 18–20. Meanwhile, the expected value of opening 11 Teddy Bear crates exceeded the bundle cost on six fully priced dates. The two findings answer different questions. A favorable opening value on one day says little about holding the contents for another week.

[Daily bundle estimates](november-bundles.csv) · [Returns for all 50 Teddy Bear equips](november-holds.csv)

## 1. Opening a bundle versus selling coupons

We compared the expected resale value of 11 random rewards with the value of spending the same NX on Selective 5-slot Coupons. The December 5 audit required a price for every reward covering 100% of the pull probability, plus a same-day coupon price. Sixteen November crate-days passed that test in the active-sale sample.

| Crate and window | Estimated value of 11 pulls in NX | Gap to bundle cost | Interpretation |
|---|---:|---:|---|
| Teddy Bear · Nov 5 | 38,529 | +10.08% | First fully priced date |
| Teddy Bear · Nov 6–13 | 29,120–34,317 | −16.80% to −1.95% | Below cost for eight consecutive days |
| Teddy Bear · Nov 14–17 | 35,518–38,399 | +1.48% to +9.71% | Recovered before removal |
| Teddy Bear · Nov 18 | 38,589 | +10.25% | Sale ended at maintenance |
| Black Friday · Nov 29 | 40,702 | −16.93% | Below the 49,000 NX cost |
| Black Friday · Nov 30 | 46,484 | −5.13% | Gap narrowed but remained negative |

**The six above-cost dates were November 5 and 14–18.** Excluding the maintenance boundary leaves five. November 18’s daily prices may include sales after purchases closed. The comparison cannot establish whether someone could have bought and sold at those prices simultaneously.

For each item, multiply its pull probability by its daily median sale price in mesos. Sum across all rewards and multiply by 11. Convert to NX by multiplying by 5,000 and dividing by the same day’s coupon price. The percentage gap equals 100 × (estimated bundle NX / actual bundle cost − 1).

The bundle costs were 35,000 NX for [Teddy Bear](https://ms-classic.com/fashion/crates/teddy-bear-mystery-fashion-crate) and 49,000 NX for [Black Friday](https://ms-classic.com/fashion/crates/black-friday-mystery-fashion-crate). The same assumed 3% resale fee on both routes cancels in the comparison. If only the reward side incurs that fee, November 14 falls below break-even. The model uses the standalone 5,000 NX coupon convention throughout and omits the November 29 promotion. A single opening can differ substantially from its expected value.

### Why other dates were excluded

| Rotation | Audit finding |
|---|---|
| Founder | Sales ended October 28. Residual openings could not establish a fresh November purchase. |
| Grand Launch and Halloween | Seven and two reward prices, respectively, were missing in the November 1–4 window. |
| Teddy Bear | November 4 covered only 31% of pull probability. |
| Tania | The later audit found only 96% coverage on November 18–19 and 92% on November 29–30. Earlier claims of complete late-month coverage were withdrawn. |
| Black Friday | November 25–28 lacked both Frog ring prices. Coverage was 97.5%. |

Incomplete dates remain unclassified. This prevents a missing rare reward from being silently valued at zero. The two Black Friday observations cannot characterize its full rotation.

## 2. How long did the rebound last?

The archived release-date study uses November 4 as day zero. It compares each item’s median coupon-adjusted price on November 8–10 with two later windows, keeping the same entry period for both. Each equip gets equal weight regardless of rarity.

| Follow-up | Above entry | Median item return |
|---|---:|---:|
| Nov 15–17, before removal | 45 of 50 | +26.26% |
| Nov 22–24, after removal | 10 of 50 | −3.89% |

Of the 45 early gainers, 35 dropped below entry and 10 stayed above it. Teddy Bear Headgear went from +33.33% to +7.12%, while Teddy Bear Costume went from +29.01% to −2.62%. These are benchmark-relative changes before fees. They do not measure the profit from selling a whole inventory.

The [main study](README.md) uses the last three days before removal as entry. Its Teddy Bear result answers a different question about buying near retirement. Neither comparison isolates the effect of retirement from shifts in demand or other releases.

## 3. What the market data could tell us

The November 17–23 versus November 24–30 screen compared medians of daily sold medians. It matched 205 cosmetics with at least 1,000 rolling wearer observations and five recent trading days. White High Top rose 20% on 194 weekly sales. Brown Dress Shoes rose 41.4% on 33. The larger change had much less trading activity behind it.

A separate liquidity check divided weekly sales by the December 1 seller count. Beaded Cross Earrings recorded 693 sales across a snapshot of 55 sellers (12.6 per seller), compared with 1,102 sales and 122 sellers for Fluffy Cat Hood (9.0). A seller can hold multiple copies or restock. This ratio cannot establish how many copies remain.

### Why cheap equips can retain value

Eligible unbound rewards can be converted to stamps. The [five-stamp palette exchange](https://ms-classic.com/guides/aurora-stamps-guide) gives otherwise low-demand pieces a common use. At a hypothetical 330,000-meso palette sale and a 3% fee, the implied break-even cost is 64,020 mesos per eligible piece before other costs. That is a conditional conversion value. It depends on eligibility and finding a buyer. We lack a matched November palette series to test how closely prices followed it.

## Conclusion

For low-priced equips, start by separating the value of conversion from demand for the cosmetic itself. Then compare coupon-adjusted price changes with actual sales activity and check whether the improvement persists after rotation. November gave us a reason to test that approach. It did not establish a reliable rule that cheap items appreciate when their crate disappears.

## Evidence and limits

This report consolidates the December 2 liquidity screen, December 3 release-window panel and December 5 bundle reconstruction and coverage correction. The CSVs contain derived research figures. Bundle values use archived secondary daily sold medians, including [MetaCW](https://metacw.com/price-check/5680001) for the Black Friday benchmark. They are not HeneFM rolling 24-hour averages. The archived bundle totals are rounded to whole NX. The tables let readers check the differences and holding statistics. Rebuilding each probability-weighted total would require the underlying daily prices and odds.
