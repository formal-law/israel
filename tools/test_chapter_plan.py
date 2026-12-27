"""Run with python3 -B tools/test_chapter_plan.py."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from chapter_plan import digest, jobs_per_edition, report, split_plan


class ChapterPlan(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.folder = root / "law.units"
        self.folder.mkdir()
        self.rules = root / "rules.law"
        self.receipt = root / "law.slices.json"
        self.parts = {"a": "shared\nfirst\n", "b": "second\nshared\n", "c": "third\n"}
        self.rules.write_text("".join(self.parts.values()))
        assemblies = {}
        for name, contents in self.parts.items():
            (self.folder / f"{name}.law").write_text(contents)
            assemblies[name] = dict(books=[f"{name}.law"], record="test.law", contract="test.contract")
        assemblies["b"]["books"].insert(0, "a.law")
        assemblies["c"]["books"].insert(0, "extract.law")
        (self.folder / "extract.law").write_text("shared\n\nfirst\n")
        (self.folder / "test.law").touch()
        (self.folder / "test.contract").touch()
        layout = dict(parts=list(self.parts), assemblies=assemblies)
        (self.folder / "split.json").write_text(json.dumps(layout))
        self.update_receipt()

    def update_receipt(self):
        files = {p.name: digest(p) for p in self.folder.iterdir() if p.name != "split.json"}
        info = dict(rules=digest(self.rules), spec=digest(self.folder / "split.json"), files=files)
        self.receipt.write_text(json.dumps(info))

    def test_whole_parts_and_ambiguous_extract(self):
        _, _, spans, also, extracts = split_plan(self.receipt, self.rules)
        self.assertEqual(spans, {"a": (1, 2), "b": (3, 4), "c": (5, 5)})
        self.assertEqual(also, {"a": {"b", "c"}, "b": {"c"}, "c": set()})
        self.assertEqual(extracts, {"extract.law": {"a": 2, "b": 1}})

    def test_changed_contract(self):
        (self.folder / "test.contract").write_text("changed")
        with self.assertRaisesRegex(ValueError, "Stale receipt"):
            split_plan(self.receipt, self.rules)

    def test_rehashed_receipt_does_not_hide_wrong_order(self):
        (self.folder / "extract.law").write_text("second\nfirst\n")
        self.update_receipt()
        with self.assertRaisesRegex(ValueError, "ordered extract"):
            split_plan(self.receipt, self.rules)

    def test_rehashed_receipt_does_not_hide_missing_rules(self):
        self.rules.write_text(self.rules.read_text() + "fourth\n")
        self.update_receipt()
        with self.assertRaisesRegex(ValueError, "do not reproduce"):
            split_plan(self.receipt, self.rules)

    def test_manifest_can_load_a_single_chapter(self):
        job = self.rules.parent / "one.parts"
        job.write_text("book law.units/a.law\n")
        job.with_suffix(".contract").write_text("define check_one\n")
        with patch("chapter_plan.ROOT", job.parent), redirect_stdout(StringIO()) as output:
            report(job, self.rules, None, False)
        self.assertIn("manifest, 1 check", output.getvalue())

    def test_current_and_historical_jobs(self):
        jobs = {"old": {("earlier", ())}, "combined": {("latest", ()), ("later", ("shared",)), ("earlier", ())}}
        self.assertEqual(jobs_per_edition(jobs, "later"), {"earlier": {"old", "combined"}, "later": {"combined"}})


if __name__ == "__main__":
    unittest.main()
