"""Check which tests survey.py reports. Run with python3 -B tools/test_survey.py."""
from contextlib import redirect_stdout
import csv
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import survey


class Survey(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "israel"
        self.write("inventory/revised.json", "{}")
        for law in ("sale", "rent"):
            self.write(f"../lawbook-israel/{law}/rules.law")
            self.write(f"publications/2001/files/{law}/rules.law")
        self.write("publications/1990/files/sale/rules.law")

    def write(self, path, text=""):
        path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def report(self, *args):
        events = self.root / "publications"
        output = StringIO()
        with patch.multiple(survey, ROOT=self.root, EVENTS=events, BOOK=self.root.parent / "lawbook-israel"), \
                patch("test.EVENTS", events), patch("sys.argv", ["survey.py", *args]), redirect_stdout(output):
            survey.main()
        return output.getvalue()

    def test_revision_levels(self):
        prefix = "every section; cases from the text; clean readings in a row: "
        for status, level in [
            ("first approximation", "first approximation"),
            ("second approximation", "second approximation"),
            (prefix + "0", "further readings pending"),
            (prefix + "1", "further readings pending"),
            (prefix + "2", "two clean readings"),
            ("unrecognized", "unknown"),
        ]:
            self.assertEqual(survey.revision_level("rent", {"rent": status}), level)

    def test_passes_include_unpublished_titles_and_only_latest_texts(self):
        self.write("inventory/revised.json", json.dumps({"sale": "first approximation", "rent": "other"}))
        self.write("inventory/mapping.json", json.dumps({"folders": {"rent": "lease", "draft": "new"}}))
        self.write("publications/1990/files/sale/text.he.txt", "ignored")
        self.write("publications/2001/files/sale/text.he.txt", "one two")
        self.write("publications/2001/files/rent/text.he.txt", "one  two\nthree")
        self.write("publications/2002/files/draft/text.he.txt", "one")
        self.write("publications/2002/files/draft/rules.law", "נתון מבחן(תיק)")
        report = self.report("--passes")
        self.assertRegex(report, r"unrevised as a whole\s+1\s+1")
        self.assertRegex(report, r"first approximation\s+1\s+2")
        self.assertRegex(report, r"unknown\s+1\s+3")
        self.assertRegex(report, r"Total\s+3\s+6")
        with patch("sections.TITLES", {"sale": ("sales", "", "")}):
            rows = list(csv.DictReader(StringIO(self.report("--passes", "--csv"))))
        self.assertEqual([r["id"] for r in rows], ["new", "sales", "lease"])
        self.assertEqual((rows[0]["edition"], rows[0]["case"]), ("2002", "1"))
        self.assertEqual((rows[1]["words"], rows[1]["level"]), ("2", "first approximation"))

    def test_one_job_reads_two_editions_and_another_law(self):
        self.write("tests/civil/both.parts", """book ../../publications/1990/files/sale/rules.law as old
book ../../../lawbook-israel/sale/rules.law as current
book ../../../lawbook-israel/rent/rules.law as lease
""")
        self.write("tests/sale/old.slices.json", json.dumps({"book": "../../publications/1990/files/sale/rules.law"}))
        self.write("tests/sale/new.slices.json", json.dumps({"book": "../../../lawbook-israel/sale/rules.law"}))
        report = self.report("sale")
        self.assertEqual(report.count("tests/civil/both.parts"), 1)
        self.assertIn("tests/sale/old.slices.json  publications/1990", report)
        self.assertIn("tests/sale/new.slices.json  lawbook-israel (--draft reads 2001)", report)
        self.assertIn("tests/civil/both.parts", self.report("rent"))
        rows = {row["law"]: row for row in csv.DictReader(StringIO(self.report("--csv")))}
        self.assertEqual((rows["sale"]["editions"], rows["sale"]["tests"]), ("2", "3"))
        self.assertEqual(rows["rent"]["tests"], "1")

    def test_includes_are_relative_to_the_file_that_names_them(self):
        self.write("tests/civil/link.parts", "include ../shared/group/list.parts # use both\n")
        self.write("tests/shared/group/list.parts", "include ../source.parts\n")
        self.write("tests/shared/source.parts", "book ../../../lawbook-israel/sale/rules.law\n"
                   "book ../../publications/1990/files/sale/rules.law as old\n")
        report = self.report("sale").split("Tests:\n")[1]
        self.assertEqual(report.count("tests/civil/link.parts"), 1)
        self.assertIn("publications/1990 via tests/shared/group/list.parts -> tests/shared/source.parts", report)
        self.assertIn("lawbook-israel (--draft reads 2001) via tests/shared/group/list.parts", report)
        self.assertEqual(len(report.splitlines()), 1)

    def test_only_scheduled_tests_and_actual_source_paths_count(self):
        book = "../../../lawbook-israel/sale/rules.law"
        self.write("tests/shared/unreferenced.parts", f"book {book}\n")
        self.write("tests/civil/nested/ignored.parts", f"book ../{book}\n")
        self.write("tests/civil/read.parts", f"# book {book}\nbook ../../../lawbook-israel/rent/rules.law # {book}\n")
        self.write("tests/civil/read.answers.json", json.dumps({"source": book}))
        self.write("tests/civil/read.slices.json", json.dumps({"book": "../../../lawbook-israel/rent/rules.law", "note": book}))
        self.assertNotIn("tests/", self.report("sale"))
        self.assertIn("1 without tests", self.report())

    def test_chapter_jobs_use_the_matching_receipt_and_edition(self):
        for stem, book in [("old", "../../publications/1990/files/sale/rules.law"),
                           ("new", "../../../lawbook-israel/sale/rules.law")]:
            self.write(f"tests/sale/{stem}.slices.json", json.dumps({
                "book": book, "files": {"part.law": "", "excerpt.law": "", "record.law": ""}}))
            self.write(f"tests/sale/{stem}.units/split.json", json.dumps({"assemblies": {
                "part": {"books": ["part.law", "excerpt.law", "unlisted.law"], "record": "record.law"}}}))
            for name in ("part", "excerpt", "record", "unlisted"):
                self.write(f"tests/sale/{stem}.units/{name}.law")
        self.write("tests/sale/now.parts", "book new.units/part.law\nbook new.units/excerpt.law\n")
        self.write("tests/shared/from.parts", "book ../sale/old.units/excerpt.law\n")
        self.write("tests/civil/pinned.parts", "include ../shared/from.parts\n")
        self.write("tests/sale/ignored.parts", "book old.units/record.law\nbook old.units/unlisted.law\n"
                   "book missing.units/part.law\nrecord old.units/part.law\n")
        report = self.report("sale")
        self.assertIn("tests/sale/now.parts  lawbook-israel (--draft reads 2001)", report)
        self.assertIn("tests/civil/pinned.parts  publications/1990 via tests/shared/from.parts", report)
        self.assertNotIn("ignored.parts", report)
        rows = {row["law"]: row for row in csv.DictReader(StringIO(self.report("--csv")))}
        self.assertEqual(rows["sale"]["tests"], "4")

    def test_circular_include_is_reported(self):
        self.write("tests/civil/bad.parts", "include ../shared/loop.parts\n")
        self.write("tests/shared/loop.parts", "include ../civil/bad.parts\n")
        with self.assertRaisesRegex(ValueError, "Circular include"):
            self.report("sale")


if __name__ == "__main__":
    unittest.main()
