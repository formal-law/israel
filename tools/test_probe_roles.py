"""Run with python3 -B tools/test_probe_roles.py. Uses Hereby on a tiny draft."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import audit_roles
import cases
import probe_record
import probe_roles as probe
import probe_roster


RULES = """תפקיד Sender = אדם
תפקיד Recipient = אדם
נתון sent(by:Sender,parcel:Parcel,to:Recipient) סגור
"""
FACTS = """## Two directions
כן sent(A, Box, B)
? yes: sent(@A,@Box,@B)
? no: sent(@B,@Box,@A)
"""


class Probe(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.folder = root / "tests" / "sample"
        book = root / "released"
        self.rules = root / "publications" / "draft" / "files" / "mail" / "rules.law"
        self.rules.parent.mkdir(parents=True)
        self.rules.write_text(RULES)
        published = book / "mail" / "rules.law"
        published.parent.mkdir(parents=True)
        published.write_text("# Only the draft defines the input under test.\n")
        for module in (probe_record, audit_roles):
            self.enterContext(patch.object(module, "ROOT", root))
        self.enterContext(patch.object(probe_record, "BOOK", book))
        self.enterContext(patch.object(audit_roles, "titles", return_value={"mail": "sample"}))
        self.enterContext(patch.object(audit_roles, "latest", return_value={"mail": self.rules.parent}))
        self.folder.mkdir(parents=True)
        relative = lambda path: os.path.relpath(path, self.folder)
        lexicon = relative(probe_record.LEXICON)
        (self.folder / "one.parts").write_text(
            f"book {relative(published)} lexicon {lexicon}\nrecord one.law lexicon {lexicon}\n")
        self.generate(FACTS)

    def generate(self, source):
        (self.folder / "one.facts").write_text(source)
        items = cases.parse(source, {})
        record = cases.complete(self.rules.read_text(), items)
        (self.folder / "one.law").write_text("# Written by tools/cases.py from one.facts. Change that file.\n" + record)
        (self.folder / "one.contract").write_text(cases.contract(items[0][2]))

    def run_probe(self):
        with redirect_stdout(StringIO()) as output:
            probe.probe("sample", "one.facts", 2)
        return output.getvalue()

    def test_shared_carrier_swapped_in_a_temporary_record(self):
        originals = {p: p.read_bytes() for p in self.folder.iterdir()}
        result = self.run_probe()
        self.assertIn("positions 1 and 3", result)
        self.assertIn("case1 (question line 3), case2 (question line 4)", result)
        self.assertEqual(originals, {p: p.read_bytes() for p in self.folder.iterdir()})

    def test_unchanged_and_invalid_are_distinct(self):
        self.generate(FACTS.split("?")[0] + "? yes: sent(@A,@Box,@B) or sent(@B,@Box,@A)\n")
        self.assertIn("No change", self.run_probe())
        self.rules.write_text(RULES + "הנחה sent(@A,@Box,@B)\n")
        with self.assertRaisesRegex(SystemExit, "Invalid swapped record"):
            self.run_probe()

    def test_select_two_of_three_people_by_absolute_position(self):
        self.rules.write_text(RULES.replace("to:Recipient", "to:Recipient,via:אדם"))
        self.generate("## Delivery\nכן sent(A, Box, B, C)\n"
                      "? yes: sent(@A,@Box,@B,@C)\n"
                      "? no: sent(@A,@Box,@C,@B)\n"
                      "? no: sent(@C,@Box,@B,@A)\n")
        with self.assertRaisesRegex(ValueError, "positions"):
            self.run_probe()
        for pair in [(2, 4), (1, 1), (0, 3), (3, 5)]:
            with self.assertRaisesRegex(ValueError, "different person"):
                probe.probe("sample", "one.facts", 2, pair)
        with redirect_stdout(StringIO()) as output:
            probe.main(["sample", "one.facts", "2", "--positions", "4", "3"])
        self.assertIn("positions 3 and 4", output.getvalue())
        self.assertIn("case1 (question line 3), case2 (question line 4)", output.getvalue())
        self.assertNotIn("case3", output.getvalue())

    def test_bad_baseline_stale_sliced_and_other_manifests(self):
        self.generate(FACTS.replace("? yes:", "? no:"))
        with self.assertRaisesRegex(ValueError, "Original contract"):
            self.run_probe()
        (self.folder / "one.facts").write_text(FACTS)
        with self.assertRaisesRegex(ValueError, "stale claim"):
            self.run_probe()
        (self.folder / "one.law").write_text("")
        with self.assertRaisesRegex(ValueError, "is stale"):
            self.run_probe()
        (self.folder / "one.parts").write_text("include other.parts\n")
        with self.assertRaisesRegex(ValueError, "manifest"):
            self.run_probe()
        (self.folder / "one.facts").write_text("# slice sample.slices.json unit\n" + FACTS)
        with self.assertRaisesRegex(ValueError, "Sliced"):
            self.run_probe()

    def test_extra_candidate_can_change_a_different_measurement(self):
        self.rules.write_text("""נתון days(Worker,Days) פתוח
הגדרה long(w:Worker)
  לפי "14" אם קיים d:Days (days(w,d) וגם d > 14)
""")
        self.generate("## One known absence\nכן days(A,14)\n? no: long(@A)\n")
        original = (self.folder / "one.law").read_bytes()
        def trial(value):
            with redirect_stdout(StringIO()) as output:
                probe_roster.probe("sample", "one.facts", "Days", value)
            return output.getvalue()
        self.assertIn("case1 (question line 3)", trial(15))
        self.assertIn("No change", trial(13))
        self.assertEqual(original, (self.folder / "one.law").read_bytes())
        with self.assertRaisesRegex(ValueError, "already present"):
            trial(14)
        with self.assertRaisesRegex(ValueError, "numeric roster"):
            probe_roster.probe("sample", "one.facts", "Worker", 15)
        self.rules.write_text(self.rules.read_text().replace("פתוח", "סגור"))
        self.assertIn("No change", trial(15))

    def test_extra_recipient_can_reopen_a_denial(self):
        self.rules.write_text(RULES.replace("סגור", "פתוח"))
        self.generate("## Everyone in this record was ruled out\nלא sent(A,Box,A)\nלא sent(A,Box,B)\n"
                      "? no: some q:Recipient (sent(@A,@Box,q))\n? no: sent(@A,@Box,@B)\n")
        originals = {p: p.read_bytes() for p in self.folder.iterdir()}
        with redirect_stdout(StringIO()) as output:
            probe_roster.main(["sample", "one.facts", "אדם", "נוסף"])
        self.assertIn("case1 (question line 4)", output.getvalue())
        self.assertNotIn("case2", output.getvalue())
        self.assertEqual(originals, {p: p.read_bytes() for p in self.folder.iterdir()})
        for invalid in ["A", "A, B", "C\nכן sent(A,Box,C)", "אין", "-1", 1]:
            with self.assertRaises(ValueError):
                probe_roster.extend((self.folder / "one.law").read_text(), "אדם", invalid)
        with self.assertRaisesRegex(ValueError, "populated"):
            probe_roster.extend("סוג אדם = אין\n", "אדם", "C")

    def test_negative_duplicate_variable_and_identical(self):
        groups = [dict(kind="input", name="sent", positions=[1, 3])]
        negative = "לא sent(A, Box, B) # keep this comment"
        swapped, _ = probe.swap(negative, negative + "\n", groups)
        self.assertEqual(swapped, "לא sent(B, Box, A) # keep this comment\n")
        for other in ["כן sent(B,Box,A)", "לא sent(B,Box,A)", "משתנה sent(B,Box,A) = shared"]:
            with self.assertRaisesRegex(ValueError, "already recorded"):
                probe.swap(negative, negative + "\n" + other, groups)
        for invalid in ["משתנה sent(A,Box,B) = shared", "כן sent(A,Box,A)"]:
            with self.assertRaises(ValueError):
                probe.swap(invalid, invalid, groups)

    def test_engine_errors_cannot_distinguish_direction(self):
        for code, status in [(1, "error"), (-9, "counterexample"), (0, "counterexample"), (2, "verified")]:
            data = dict(format="law.verify/1", status=status, failure={"reason": "limit"})
            result = CompletedProcess([], code, json.dumps(data).encode(), b"failed at case1")
            with patch.object(probe_record.subprocess, "run", return_value=result), self.assertRaises(ValueError):
                probe_record.verify("manifest", "contract", 1)

    def test_limit_reports_why_the_comparison_did_not_finish(self):
        data = dict(format="law.verify/1", status="error",
                    failure=dict(reason="limit", resource="parameters", requested=21, bound=16))
        result = CompletedProcess([], 1, json.dumps(data).encode(), b"")
        with patch.object(probe_record.subprocess, "run", return_value=result), self.assertRaisesRegex(
                ValueError, "parameters .*21 requested, bound 16.* No comparison"):
            probe_record.verify("manifest", "contract", 1)


if __name__ == "__main__":
    unittest.main()
