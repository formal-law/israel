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

    def test_circular_include_is_reported(self):
        self.write("tests/civil/bad.parts", "include ../shared/loop.parts\n")
        self.write("tests/shared/loop.parts", "include ../civil/bad.parts\n")
        with self.assertRaisesRegex(ValueError, "Circular include"):
            self.report("sale")


if __name__ == "__main__":
    unittest.main()
