"""Run with python3 -B tools/test_audit_measurements.py. No engine needed."""
from contextlib import redirect_stderr, redirect_stdout
import csv
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import audit_measurements as audit


OFFER = """נתון שנים_בין_סמוכים(קרן,פעולה,מספר) פתוח
הגדרה מותר(ק:קרן,פ:פעולה)
  לפי "47" אם קיים י:מספר (שנים_בין_סמוכים(ק,פ,י) וגם (י <= 1 או י <= 15))
"""
LIMIT = "הנחה כל ק:קרן (כל פ:פעולה (מספר ד:מספר (שנים_בין_סמוכים(ק,פ,ד)) <= 1))\n"


class Measurements(unittest.TestCase):
    def test_known_interval_and_repair(self):
        self.assertEqual(list(audit.candidates(OFFER)), [(1, 3)])
        self.assertEqual(list(audit.candidates(OFFER + LIMIT)), [])

    def test_other_constraints_leave_the_candidate(self):
        for assumption in (LIMIT.replace("<= 1", "<= 2"), LIMIT.replace("ק,פ,ד", "@א,פ,ד"),
                           LIMIT.replace("ק,פ,ד", "ד,פ,ק"), LIMIT.replace("מספר ד:", "מספר א:")):
            self.assertEqual(list(audit.candidates(OFFER + assumption)), [(1, 3)])

    def test_assumptions_apply_independently_of_declaration_order(self):
        other = OFFER.replace("שנים_בין_סמוכים", "חודשים_בין_סמוכים")
        self.assertEqual(list(audit.candidates(LIMIT + other + OFFER)), [(2, 4)])

    def test_named_fields_and_local_variables(self):
        source = """נתון שירות(עובד, אורך:ימים) פתוח
נתון גיל(אדם,כמות) פתוח
  לפי "1" עבור ע:עובד, ד:ימים אם שירות(ע,ד) וגם 25 >= ד
  לפי "2" אם קיים ג:כמות (גיל(א,ג) וגם ג = 18)
  לפי "3" אם קיים ד:ימים (ד > 30 וגם שירות(ע,ד) וגם שירות(א,ד))
"""
        self.assertEqual(list(audit.candidates(source)), [(1, 3), (2, 4), (1, 5)])

    def test_skip_dates_amounts_and_closed_or_unrelated_values(self):
        source = """נתון מועד(אדם,תאריך) פתוח
נתון תשלום(אדם,סכום) פתוח
נתון גיל(אדם,מספר) סגור
נתון ספירה(ימים,אדם) פתוח
נתון שירות(אדם,ימים) פתוח
  לפי "1" עבור ת:תאריך,ס:סכום,ג:מספר אם מועד(א,ת) וגם ת > 20260101 וגם תשלום(א,ס) וגם ס < 3 וגם גיל(א,ג) וגם ג >= 18
  לפי "2" אם קיים ד:ימים (ספירה(ד,א) וגם ד > 3)
  לפי "3" אם קיים ד:ימים (שירות(א,ד) וגם ג > 3)
  לפי "4" אם קיים ד:ימים (שירות(א,ד)) וגם קיים ד:ימים (ד <= 12)
  לפי "5" אם קיים ד:ימים (שירות(א,ד) וגם ד > ג)
  לפי "6" אם שירות(א,ד) וגם ד >= 3
  לפי "7" אם קיים ד:ימים (עוד_שירות(א,ד) וגם ד > 1)
  לפי "8" אם אינו קיים ד:ימים (שירות(א,ד) וגם ד > 1)
  לפי "9 ד > 3" אם קיים ד:ימים (שירות(א,ד)) # ד > 1
"""
        self.assertEqual(list(audit.candidates(source)), [])

    def test_all_units_keeps_each_comparison_and_the_bound_check(self):
        source = OFFER.replace("שנים_בין_סמוכים", "הפקדה").replace("מספר", "סכום")
        bound = LIMIT.replace("שנים_בין_סמוכים", "הפקדה").replace("ד:מספר", "ד:סכום")
        self.assertEqual(list(audit.candidates(source)), [])
        self.assertEqual(list(audit.candidates(source, all_units=True)), [(1, 3)])
        self.assertEqual(list(audit.candidates(bound + source, all_units=True)), [])


class Reports(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.enterContext(patch.object(audit, "ROOT", root))
        self.enterContext(patch.object(audit, "TITLES", {"ותיק": ("legacy",)}))
        (root / "inventory").mkdir()
        (root / "inventory/mapping.json").write_text(json.dumps({"folders": {"חדש": "il123"}}))
        for edition, title, source in [("2026", "חדש", OFFER + LIMIT), ("2025א", "חדש", OFFER),
                                       ("2024", "חדש", OFFER), ("2024", "ותיק", OFFER)]:
            path = root / "publications" / edition / "files" / title
            path.mkdir(parents=True)
            (path / "rules.law").write_text(source)

    def report(self, *args):
        with redirect_stdout(StringIO()) as output:
            audit.main(args)
        self.assertTrue(output.getvalue().isascii())
        return output.getvalue()

    def test_each_edition_once_and_only_requested_ids(self):
        rows = list(csv.reader(self.report("--csv", "il123", "il123").splitlines()))
        self.assertEqual(rows, [["id", "edition", "declaration", "use"],
                                ["il123", "2024", "1", "3"], ["il123", "2025\\u05d0", "1", "3"]])
        self.assertIn("4 editions scanned. 3 candidate declarations in 2 titles.", self.report())
        self.assertIn("legacy  2024  declaration 1  uses 3", self.report("legacy"))

    def test_unknown_reader_id(self):
        with redirect_stderr(StringIO()) as err, self.assertRaises(SystemExit):
            audit.main(["missing"])
        self.assertIn("Unknown reader ID", err.getvalue())


if __name__ == "__main__":
    unittest.main()
