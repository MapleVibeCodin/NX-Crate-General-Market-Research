# NX crate market research

**MapleStory Classic · Research update, December 27, 2026**

Do cheaper NX equips retain more value after a crate leaves rotation? In three of four historical crates, the cheapest quarter had a lower median return than the remaining equips. In Teddy Bear, the cheapest quarter lost less. The sample spans just three retirement dates, so price alone is a weak basis for deciding what to hold.

[238 equipment observations](equipment.csv) · [December market benchmarks](benchmarks.csv) · [Reproduce the equipment analysis](replay.py) · [Methods and fields](METHODOLOGY.md)

## [November study · Crate value and holding periods](NOVEMBER.md)

Teddy Bear’s 11-pull expected value exceeded 35,000 NX on six fully priced November dates, including the maintenance day. Of 50 equips measured from a common entry window, 45 gained before removal and only 10 remained above entry in the later window.

[Daily bundle estimates](november-bundles.csv) · [All 50 item returns](november-holds.csv)

## How lower-priced items performed

Returns compare coupon-adjusted median prices in the three days before retirement with days 11–13 afterward. They exclude fees. Each cell shows the median change and the number of outcomes observed out of the number selected.

| Crate | Retirement | Cheapest quarter | Remaining equips |
|---|---|---:|---:|
| Founder | Oct 28 | +3.89% (12/12) | +21.87% (38/38) |
| Grand Launch | Nov 4 | +44.68% (10/12) | +131.25% (33/36) |
| Halloween | Nov 4 | +60.28% (10/10) | +102.74% (30/30) |
| Teddy Bear | Nov 18 | −14.67% (11/12) | −18.90% (38/38) |

The December 3 research snapshot contains 188 historical item–crate pairs and 50 Black Friday entries. Six historical outcomes are missing. The snapshot has no Black Friday follow-up values, so all 50 remain ungraded here. These observations describe past rotations.

## Which signals found the five biggest gainers?

A hit means a selection landed among that crate’s five highest observed returns. Each rule selected five items per crate.

| Selection rule | Founder | Grand Launch | Halloween | Teddy Bear | Hits |
|---|---:|---:|---:|---:|---:|
| Highest reported trading volume | 2 | 1 | 1 | 1 | 5/20 |
| Stronger price momentum relative to volume growth | 2 | 1 | 3 | 0 | 6/20 |

The second rule gained two hits in Halloween and lost one in Teddy Bear. It was one of 16 rules explored on these same crates. The one-hit difference needs testing on new rotations.

## December market check

The latest manual snapshot was captured December 26. To avoid a potentially incomplete final day, this comparison uses December 16–20 and December 21–25. Each series starts at 100. The index compares five-day medians of daily typical asking prices.

| Series | Later ask index | Later coupon-adjusted index | Median listings, earlier → later | Reported sales, earlier → later |
|---|---:|---:|---:|---:|
| Selective 5-slot Coupon | 100.00 | 100.00 | 174 → 147 | 4,007 → 3,069 |
| Mystery Fashion Crate | 76.70 | 72.44 | 25 → 110 | 170 → 1,335 |
| Holiday Mystery Fashion Crate | 515.62 | 501.31 | 123 → 24 | 1,358 → 315 |

The holiday crate’s asking index rose roughly fivefold while reported sales fell about 77%. That makes the apparent gain difficult to interpret. Thin listings can move asking prices sharply without demonstrating what a buyer paid. The standard crate moved in the opposite direction. Neither series establishes a return on the equips inside.

[Prices from HeneFM](https://henefm.com) for the December comparison. Only derived window summaries are shown. The earlier equipment study uses archived coupon-normalized research figures. No synchronized palette series was available, so the palette effect remains untested.

## Reproduce the results

Run `python replay.py` with Python 3.9 or newer. The script uses only the standard library and reads [equipment.csv](equipment.csv).

## Next study

Test whether supply, sales volume and palette prices improve forecasts across 300+ equips. This personal study requests up to 90 days of daily HeneFM `history` per item. Local collection, retention and AI-assisted analysis of API data are pending approval.
