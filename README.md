# NX Market Research

**MapleStory Classic · Personal research proposal · Synthetic demonstration**

Which lower-priced NX equips from randomized boxes retain their value after the box leaves rotation? This project tests whether changes in supply, reported sales, 5-slot coupon prices and palette prices improve a simple forecast of resale value.

## For HeneFM reviewers

This is a private, non-commercial research proposal with a public demonstration. I want to understand which items I already own may be worth holding. The project has no live listing scanner, deal alerts, automated trading or public data feed.

| Review topic | Plan |
| --- | --- |
| Scope | 300+ box equips plus coupon and palette benchmarks, up to 90 days per item |
| Access requested | Daily `history` only for the initial study |
| Hosting | Offline Python demo. No server deployed. Local API use would require HeneFM's approval. |
| Storage | Only synthetic records in this repository. Bulk retention and AI-assisted analysis require separate confirmation. |
| Attribution for future authorized outputs | [Prices from HeneFM](https://henefm.com) |

Read the [API and data handling plan](API_USAGE.md), [study design](METHODOLOGY.md) and [field definitions](DATA_DICTIONARY.md).

## Run the example

With Python 3.9 or newer, run `python analyze.py` in this directory. No account, key, network access or package installation is needed.

The [fictional sample](sample_data.csv) follows two equips and two benchmarks over 14 days. The script compares the median daily reported sale price across two weeks. It skips missing observations and reports coverage.

| Fictional series | Week 1 median | Week 2 median | Change |
| --- | ---: | ---: | ---: |
| Equip A | 100,000 | 120,000 | +20% |
| Equip B | 100,000 | 95,000 | −5% |
| 5-slot coupon | 500,000 | 550,000 | +10% |
| Palette | 200,000 | 200,000 | 0% |

All figures are invented to illustrate the calculation. They provide no evidence of predictive performance.
