"""Run with python3 -B tools/test_pass_queue.py."""
from contextlib import redirect_stderr, redirect_stdout
import csv
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import pass_queue


class PassQueue(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "israel"
        self.write("inventory/mapping.json", json.dumps({"folders": {"rent": "lease", "gift": "gift"}}))
        self.write("inventory/revised.json", json.dumps({"gift": "second approximation"}))
        self.write("inventory/pilot.md", "| [Chapter](../tests/lease/REVIEW.md) | 1 | 1 | 0 | 0 | 0 | abcdef1 |\n")
        for name, edition, text in (("gift", "1998", "done"), ("trade", "1999", "one"),
                                    ("rent", "2000-a", "ignore"), ("rent", "2000-b", "two\n words")):
            self.write(f"publications/{edition}/files/{name}/rules.law")
            self.write(f"publications/{edition}/files/{name}/text.he.txt", text)

    def write(self, file, text=""):
        path = self.root / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def report(self, *args):
        events = self.root / "publications"
        with patch.multiple(pass_queue, ROOT=self.root, EVENTS=events, BOOK=self.root.parent / "lawbook-israel",
                            TITLES={"trade": ("sale", "", "")}), patch("test.EVENTS", events), \
                redirect_stdout(StringIO()) as out:
            pass_queue.main(args)
        return out.getvalue()

    def rows(self, *ids):
        return list(csv.DictReader(StringIO(self.report("--csv", *ids))))

    def test_resume_and_latest_words(self):
        self.write("tests/sale/current.parts", "book ../../../lawbook-israel/trade/rules.law")
        report = self.report()
        self.assertRegex(report, r"single\s+1\s+1")
        self.assertRegex(report, r"untested\s+1\s+2")
        self.assertRegex(report, r"Total\s+2\s+3")
        sale, lease = self.rows()
        self.assertEqual((sale["id"], sale["pilot"], sale["terms"]), ("sale", "no", "no"))
        self.assertEqual((lease["id"], lease["pilot"], lease["edition"]), ("lease", "yes", "2000-b"))
        self.assertEqual(lease["missing_editions"], "2000-a 2000-b")
        self.write("inventory/revised.json", json.dumps({"gift": "second approximation", "rent": "first approximation"}))
        self.assertEqual(self.rows(), [sale])
        with redirect_stderr(StringIO()), self.assertRaises(SystemExit):
            self.report("lease")

    def test_unknown_level_cannot_silently_remove_a_title(self):
        self.write("inventory/revised.json", json.dumps({"rent": "unclear"}))
        with redirect_stderr(StringIO()) as error, self.assertRaises(SystemExit):
            self.report()
        self.assertIn("Unknown revision level for lease", error.getvalue())

    def test_historical_slice_and_latest_job(self):
        self.write("tests/lease/current.parts", "book ../../../lawbook-israel/rent/rules.law")
        row, = self.rows("lease")
        self.assertEqual((row["route"], row["editions"], row["missing_editions"]), ("multiple", "2", "2000-a"))
        self.write("tests/lease/old.slices.json", json.dumps({"book": "../../publications/2000-a/files/rent/rules.law"}))
        row, = csv.DictReader(StringIO(self.report("lease")))
        self.assertEqual((row["route"], row["missing_editions"]), ("sliced", ""))

    def test_shared_folder_and_actual_co_readers(self):
        self.write("terms/lease.context")
        self.write("tests/civil/trade.parts", "book ../../../lawbook-israel/trade/rules.law")
        self.write("tests/lease/both.parts", "include ../shared/pair.parts")
        self.write("tests/shared/pair.parts", "book ../../../lawbook-israel/rent/rules.law\n"
                   "book ../../../lawbook-israel/gift/rules.law\n")
        sale, lease = self.rows()
        self.assertEqual((lease["route"], lease["test_folders"], lease["other_ids"]), ("shared", "lease", "gift"))
        self.write("tests/civil/old.parts", "book ../../publications/2000-a/files/rent/rules.law")
        sale, lease = self.rows()
        self.assertEqual((sale["route"], sale["other_ids"]), ("shared", ""))
        self.assertEqual((lease["route"], lease["test_folders"], lease["other_ids"]), ("shared", "civil lease", "gift"))
        self.assertEqual((lease["terms"], lease["missing_editions"]), ("yes", ""))


if __name__ == "__main__":
    unittest.main()
