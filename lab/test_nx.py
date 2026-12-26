import csv
import tempfile
import unittest
from pathlib import Path
from nx import FIELDS, ingest, read


class Lab(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / "test.sqlite3"
        self.source = self.db.with_suffix(".csv")
        self.row = "2026-01-01,A,100,500,3,125"

    def load(self, *rows):
        self.source.write_text("\n".join([",".join(FIELDS), *rows]), encoding="utf8")
        return ingest(self.db, self.source)

    def output(self):
        path = self.db.with_suffix(".out")
        read(self.db, path)
        with path.open(newline="") as data:
            return list(csv.DictReader(data))

    def test_empty(self):
        self.assertEqual(read(self.db)["state"], "waiting")
        self.assertFalse(self.db.exists())

    def test_batch_computes_once(self):
        stats = self.load(self.row, "2026-01-08,A,120,500,2,", "2026-01-15,A,110,500,1,")
        self.assertEqual(stats["refreshed"], 3)

    def test_repeat(self):
        self.load(self.row)
        stats = self.load(self.row)
        self.assertEqual((stats["added"], stats["refreshed"]), (0, 0))
        self.assertEqual(read(self.db)["files"], 1)

    def test_overlap(self):
        self.load(self.row)
        stats = self.load(self.row, "2026-01-08,A,240,1000,1,")
        self.assertEqual((stats["added"], stats["refreshed"]), (1, 1))
        a, b = self.output()
        self.assertEqual(float(a["sale_nx"]), 1000)
        self.assertEqual(float(a["ask_gap_pct"]), 25)
        self.assertAlmostEqual(float(b["return_7d_pct"]), 20)

    def test_backfill(self):
        self.load(*(f"2026-01-{d:02d},A,150,500,5," for d in [8, 15, 31]),
                  "2026-01-08,B,200,500,1,")
        self.assertEqual(self.load(self.row)["refreshed"], 4)
        rows = self.output()
        for idx, lag in [(1,7), (3,14), (4,30)]:
            self.assertAlmostEqual(float(rows[idx][f"return_{lag}d_pct"]), 50)
        self.assertEqual(rows[2]["return_7d_pct"], "")

    def test_missing(self):
        self.load(self.row, "2026-01-08,A,,500,,120", "2026-01-09,A,180,500,2,")
        _, b, c = self.output()
        self.assertEqual((b["units_sold"], b["sale_nx"], c["return_7d_pct"]), ("","",""))

    def test_rollback(self):
        self.load(self.row)
        for conflict in ["2026-01-01,B,90,501,1,", "2026-01-01,A,90,500,1,"]:
            with self.assertRaises(ValueError):
                self.load("2026-01-02,B,80,500,1,", conflict)
            self.assertEqual(read(self.db)["rows"], 1)

    def test_validation(self):
        for case in [[], [self.row, self.row], ["bad"], ["2026-01-08,A,nan,500,2,"],
                     ["2026-01-08,A,100,0,2,"], ["2026-01-08,A,100,500,0,"]]:
            with self.assertRaises(ValueError):
                self.load(*case)
        self.assertEqual(read(self.db)["state"], "waiting")

    def test_archive_rejected(self):
        self.source.write_text("crate,retirement,item,entry_nx,return_pct\n")
        with self.assertRaises(ValueError):
            ingest(self.db, self.source)


if __name__ == "__main__":
    unittest.main()
