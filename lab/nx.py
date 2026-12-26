"""Offline NX daily dataset processor. Python 3.10+, standard library only."""
import argparse
import csv
import hashlib
import io
import json
import math
import sqlite3
import sys
from contextlib import closing
from datetime import date
from pathlib import Path

ROOT = Path.home() / ".nx-research" / "daily-v1"
FIELDS = "day item_id median_sale coupon_sale units_sold median_ask".split()
SCHEMA = """
CREATE TABLE IF NOT EXISTS imports(
    digest TEXT PRIMARY KEY, imported_utc TEXT DEFAULT CURRENT_TIMESTAMP,
    input_rows INTEGER, added_rows INTEGER);
CREATE TABLE IF NOT EXISTS coupons(day TEXT PRIMARY KEY, price REAL NOT NULL);
CREATE TABLE IF NOT EXISTS daily(
    day TEXT, item_id TEXT, median_sale REAL, units_sold INTEGER, median_ask REAL,
    PRIMARY KEY(day,item_id));
CREATE TABLE IF NOT EXISTS features(
    day TEXT, item_id TEXT, sale_nx REAL, ask_gap_pct REAL,
    return_7d_pct REAL, return_14d_pct REAL, return_30d_pct REAL,
    PRIMARY KEY(day,item_id));
"""
# A new observation can affect its own row and later rows using it as a lag.
REFRESH = """
WITH affected AS (
 SELECT DISTINCT date(day, '+' || lag || ' days') AS day, item_id
 FROM fresh CROSS JOIN (SELECT 0 lag UNION ALL SELECT 7 UNION ALL SELECT 14 UNION ALL SELECT 30)
)
INSERT OR REPLACE INTO features
SELECT b.day, b.item_id, 5000.0 * b.median_sale / c.price,
       100.0 * (b.median_ask / b.median_sale - 1),
       100.0 * ((b.median_sale / c.price) / (w.median_sale / wc.price) - 1),
       100.0 * ((b.median_sale / c.price) / (f.median_sale / fc.price) - 1),
       100.0 * ((b.median_sale / c.price) / (m.median_sale / mc.price) - 1)
FROM affected a CROSS JOIN daily b USING(day,item_id)
CROSS JOIN coupons c ON c.day=b.day
LEFT JOIN daily w ON w.day=date(b.day,'-7 days') AND w.item_id=b.item_id
LEFT JOIN coupons wc ON wc.day=w.day
LEFT JOIN daily f ON f.day=date(b.day,'-14 days') AND f.item_id=b.item_id
LEFT JOIN coupons fc ON fc.day=f.day
LEFT JOIN daily m ON m.day=date(b.day,'-30 days') AND m.item_id=b.item_id
LEFT JOIN coupons mc ON mc.day=m.day
"""


def price(value):
    if not value:
        return None
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise ValueError("prices must be positive and finite")
    return number


def parse(raw):
    reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader, [])
    if sorted(header) != sorted(FIELDS):
        raise ValueError("expected CSV columns " + ",".join(FIELDS))
    seen = set()
    for row in reader:
        try:
            values = dict(zip(header, map(str.strip, row), strict=True))
            day, item, sale, coupon, units, ask = [values[k] for k in FIELDS]
            if date.fromisoformat(day).isoformat() != day or not item:
                raise ValueError("expected YYYY-MM-DD and nonempty item_id")
            if (day, item) in seen:
                raise ValueError("duplicate item and day")
            seen.add((day, item))
            sale, coupon, ask = map(price, (sale, coupon, ask))
            units = int(units) if units else None
            if coupon is None or (units is not None and units < 0):
                raise ValueError("expected daily coupon price and nonnegative units")
            if sale is not None and units == 0:
                raise ValueError("sale price conflicts with zero units")
            yield day, item, sale, units, ask, coupon
        except ValueError as error:
            raise ValueError(f"line {reader.line_num} - {error}") from error
    if not seen:
        raise ValueError("empty dataset")


def ingest(db, source):
    raw = source.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    db.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.executescript(SCHEMA)
        conn.execute("BEGIN IMMEDIATE")
        sql = conn.execute
        if sql("SELECT 1 FROM imports WHERE digest=?", (digest,)).fetchone():
            return dict(state="unchanged", added=0, refreshed=0, sha256=digest)
        sql("CREATE TEMP TABLE fresh(day TEXT,item_id TEXT, PRIMARY KEY(day,item_id))")
        count = 0
        for day, item, sale, units, ask, coupon in parse(raw):
            count += 1
            sql("INSERT OR IGNORE INTO coupons VALUES (?,?)", (day, coupon))
            if sql("SELECT price FROM coupons WHERE day=?", (day,)).fetchone()[0] != coupon:
                raise ValueError(f"conflicting coupon on {day}")
            old = sql("SELECT median_sale, units_sold, median_ask FROM daily "
                      "WHERE day=? AND item_id=?", (day, item)).fetchone()
            if old is not None:
                if old != (sale, units, ask):
                    raise ValueError(f"conflicting observation for {item} on {day}")
                continue
            sql("INSERT INTO daily VALUES (?,?,?,?,?)", (day, item, sale, units, ask))
            sql("INSERT INTO fresh VALUES (?,?)", (day, item))
        added = sql("SELECT count(*) FROM fresh").fetchone()[0]
        refreshed = 0
        if added:
            sql(REFRESH)
            refreshed = sql("SELECT changes()").fetchone()[0]
        sql("INSERT INTO imports(digest,input_rows,added_rows) VALUES (?,?,?)",
            (digest, count, added))
        return dict(state="updated" if added else "unchanged", added=added,
                    refreshed=refreshed, sha256=digest)


def read(db, export=None):
    if not db.exists():
        return dict(state="waiting")
    with closing(sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("BEGIN")
        if not conn.execute("SELECT 1 FROM imports LIMIT 1").fetchone():
            return dict(state="waiting")
        if export:
            rows = conn.execute("SELECT * FROM daily JOIN features USING(day,item_id) "
                                "JOIN (SELECT day,price AS coupon_sale FROM coupons) USING(day) "
                                "ORDER BY day,item_id")
            with export.open("x", newline="", encoding="utf-8") as out:
                writer = csv.writer(out)
                writer.writerow(col[0] for col in rows.description)
                writer.writerows(rows)
        return dict(state="ready", **dict(conn.execute("""
            SELECT count(*) AS rows, count(distinct item_id) AS items,
                min(day) AS first_day, max(day) AS last_day,
                count(sale_nx) AS priced, count(return_7d_pct) AS available_7d,
                count(return_14d_pct) AS available_14d, count(return_30d_pct) AS available_30d,
                (SELECT count(*) FROM imports) AS files FROM features
        """).fetchone()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("status")
    sub.add_parser("ingest").add_argument("source", type=Path)
    sub.add_parser("export").add_argument("name", type=str)
    args = parser.parse_args()
    db = ROOT / "market.sqlite3"
    try:
        if args.action == "ingest":
            result = ingest(db, args.source)
        elif args.action == "export":
            if not args.name.isalnum():
                raise ValueError("use a simple alphanumeric export name")
            dest = ROOT / (args.name + ".csv")
            result = read(db, dest)
            if result["state"] == "ready":
                result["output"] = str(dest)
        else:
            result = read(db)
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, sqlite3.Error, csv.Error, OverflowError) as error:
        sys.exit(f"Stopped - {error}")


if __name__ == "__main__":
    main()
