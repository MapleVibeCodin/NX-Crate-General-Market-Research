# Offline NX research lab

This folder runs independently of the archived retirement studies. It contains no market data. Run from this folder using Python 3.10+ with SQLite. The commands below use the Windows Python launcher. On macOS or Linux replace `py -3` with `python3`.

## While waiting

```powershell
py -3 -I nx.py status
py -3 -m unittest -v test_nx
```

Status returns `waiting` until the first valid import. Tests create synthetic rows in temporary databases and clean up afterward. No packages, API keys, network access or scheduled jobs are required. Python isolated mode keeps user packages and Python environment variables out of the CLI. This is workflow isolation, not a system sandbox.

## When a dataset arrives

Use only data approved for local storage and analysis. Keep source files outside the checkout. Verify the source, currency, item variants, date boundaries and completeness first. Map the actual delivery format to this provisional CSV contract in a separate adapter if needed. Never substitute asking prices for sales.

```powershell
py -3 -I nx.py ingest "$HOME\Downloads\nx-daily.csv"
py -3 -I nx.py status
py -3 -I nx.py export snapshot01
```

The CLI stores one market in `~/.nx-research/daily-v1/market.sqlite3`. Export writes a new CSV beside it and refuses to overwrite an existing file. Keep separate markets, servers and incompatible series out of this database. Use the printed export path for offline research. Treat item IDs as text. Keep private outputs local.

## Input contract

UTF-8 CSV, one row per stable item ID per completed UTC day. Exact column names in any order. Include every header, even for optional fields.

```csv
day,item_id,median_sale,coupon_sale,units_sold,median_ask
```

| Field | Meaning |
| --- | --- |
| day | YYYY-MM-DD |
| item_id | Stable identifier including variant if applicable |
| median_sale | Median reported sale price in mesos, blank if missing |
| coupon_sale | Required positive same-day reported sale benchmark in mesos for the 5,000 NX coupon, identical across items |
| units_sold | Nonnegative integer quantity, blank if unknown. Zero represents an observed zero |
| median_ask | Median ask in mesos, blank if unavailable |

Prices must be finite and positive. Missing observations stay missing. An absent day does not imply zero sales. A day without a usable coupon cannot be imported in v1. Resolve it upstream or hold it back and document the coverage gap.

## How processing works

- A matching SHA-256 file digest skips parsing and calculation. New files are read and checked against existing item-days. A smaller delta file reduces input work.
- Matching overlap is skipped. Duplicate keys inside one file, invalid values or conflicting revisions reject the entire batch. Review corrections separately before changing any accepted data.
- Each new observation refreshes its own features and any existing rows for that item exactly 7, 14 and 30 days later. Each affected key is processed once per batch.
- Status and export access the database read-only. Status counts coverage. Neither reruns feature calculations. The imports table records accepted digests, times and row counts.
- The features table contains sale_nx (5,000 times the sale-to-coupon ratio), ask_gap_pct (ask relative to sale), and trailing coupon-adjusted percentage changes using exact calendar lags. These are historical measurements. No forecasts are generated.
- Keep v1 definitions fixed. Give incompatible formulas or schemas a new version and database path. For reproducible experiments, retain an authorized dated export with the code commit and import digests. Backfills can change prior values. A current export alone cannot establish what was known at a past forecast date.

## Research workflow

Read the saved feature table or an authorized snapshot for new questions. Do not run the root replay script as part of daily analysis. Without new data, limit work to tests, schema checks and design. Record the study definition and holdout dates before evaluating outcomes.
