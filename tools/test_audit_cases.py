"""Run with python3 -B tools/test_audit_cases.py. Uses no engine or real case files."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from audit_cases import audit, legacy, main, situations
import cases


def situation(number, answer):
    return f'**{number}.** A situation.\n*Question:* Is "{number}" known?\n*Answer:* **{answer}.** A reason.\n\n'


class Audit(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.law = Path(temp.name) / "sample"
        self.law.mkdir()
        (self.law / "rules.law").write_text("נתון ידוע(אדם) פתוח\n")
        self.folder = Path(temp.name) / "tests" / "example"
        self.folder.mkdir(parents=True)
        self.source = self.folder / "cases.md"
        self.source.write_text("".join(situation(i, a) for i, a in enumerate(
            ["Yes", "No", "Undecided", "Disputed", "Disputed", "Yes"], 1)))
        self.skips = self.folder / "skips.txt"
        self.skips.write_text("\n6: Needs a second law.\n")
        self.facts = self.folder / "pair.facts"
        self.facts.write_text("# 1\nכן ידוע(דן)\n? ידוע(@דן)\n# 2\n? ידוע(@גל)\n# 3\nמשתנה ידוע(גד)\n? ידוע(@גד)\n"
                              "# 4\n? ידוע(@רון)\n# 5\n? ידוע(@גיל)\n## Extra\n? yes: ידוע(@דן)\n")
        self.generate(self.facts)

    def generate(self, path):
        replies = ("loaded", "always", "never", "sometimes", "never", "sometimes", "always")
        results = [CompletedProcess([], 0, reply, "") for reply in replies]
        with patch("cases.subprocess.run", side_effect=results):
            _, wrong = cases.run(self.law.name, path, {self.law.name: self.law})
        self.assertFalse(wrong)

    def test_disputed_and_extra_claims_are_separate(self):
        self.assertEqual(audit(self.folder, self.law),
                         "6 situations, 1 yes, 1 no, 1 undecided, 2 disputed (regression only), 1 skipped\n"
                         "  skipped 6: Needs a second law.")

    def test_both_paragraph_styles(self):
        original = self.source.read_text()
        for separator in ("\n", "\n\n", "  \n \t\n\n"):
            text = original.replace("\n*", separator + "*")
            self.assertEqual(situations(text), cases.written(original))
            self.source.write_text(text)
            self.assertIn("6 situations", audit(self.folder, self.law))

    def cli(self, *args):
        out, err = StringIO(), StringIO()
        with patch("audit_cases.ROOT", self.folder.parents[1]), redirect_stdout(out), redirect_stderr(err):
            failed = main(args)
        return failed, out.getvalue(), err.getvalue()

    def test_blind_output_has_only_numbered_facts_and_questions(self):
        self.source.write_text("Private preamble\n" + situation(1, "Yes") + "Private follow-up\n\n"
                               + situation(2, "No").replace("\n*", "\n\n*"))
        self.assertEqual(self.cli("--syntax"), (False, "example: 2 situations\n", ""))
        expected = '\n\n'.join(f'**{i}.** A situation.\n\n*Question:* Is "{i}" known?' for i in (1, 2))
        self.assertEqual(self.cli("--blind", "example"), (False, expected + "\n", ""))

    def test_bad_last_case_emits_nothing_even_for_the_first_case(self):
        last = situation(2, "Disputed")
        for malformed in [last.replace("*Answer:*", "Private"), last.replace("A situation.", "*Answer:* Private"),
                          last.replace("known?", "known? Answer: Private?"), last.replace("known?", "known?\nPrivate"),
                          last.replace("A situation.", "A situation.\nPrivate"), last.replace("known?", "known?\vPrivate?")]:
            self.source.write_text(situation(1, "Yes") + malformed)
            failed, out, err = self.cli("--blind", "example")
            self.assertTrue(failed)
            self.assertEqual(out, "")
            self.assertNotIn("Private", err)
            self.assertNotIn("Disputed", err)

    def test_parser_cannot_silently_drop_a_situation(self):
        first = situation(1, "Yes")
        second = situation(2, "No")
        for text in (first + first, first + situation(3, "No"), first + second.replace("*Answer:", "Lost line\n*Answer:"),
                     first + situation(2, "No-ish"), first + second + "*Question:* Another?\n", ""):
            with self.subTest(text=text), self.assertRaises(ValueError):
                situations(text)

    def test_only_explicit_exclusions(self):
        for data, error in [("", "uncovered cases: 6"), ("6:   ", "reason"), ("7: wrong", "number"),
                            ("6: one\n6: two", "duplicate skip"), ("1: already tested", "both tested and skipped")]:
            self.skips.write_text(data)
            with self.subTest(data=data), self.assertRaisesRegex(ValueError, error):
                audit(self.folder, self.law)

    def test_numbered_case_requires_one_blind_question(self):
        for text in ("# 1", "# 1\n? ", "# 1\n? yes: a", "# 1\n? a\n? no: b", "# 7\n? a", "## 1\n? a"):
            self.facts.write_text(text)
            with self.subTest(text=text), self.assertRaises(ValueError):
                audit(self.folder, self.law)

    def test_duplicate_in_another_file(self):
        other = self.folder / "another.facts"
        other.write_text(self.facts.read_text())
        self.generate(other)
        with self.assertRaisesRegex(ValueError, "duplicate case 1"):
            audit(self.folder, self.law)

    def test_stale_output(self):
        for suffix, before, after in [(".law", "דן", "רון"), (".parts", "pair.law", "other.law"),
                                      (".contract", '""1""', "1"), (".contract", "not (ידוע(@גל))", "ידוע(@גל)"),
                                      (".contract", "ידוע(@גיל)", "ידוע(@רון)"), (".contract", "define case5()", "")]:
            path = self.facts.with_suffix(suffix)
            original = path.read_text()
            path.write_text(original.replace(before, after))
            with self.subTest(before=before), self.assertRaisesRegex(ValueError, "stale"):
                audit(self.folder, self.law)
            path.write_text(original)

    def test_missing_sources_and_contracts(self):
        self.facts.with_suffix(".contract").unlink()
        with self.assertRaises(FileNotFoundError):
            audit(self.folder, self.law)
        self.facts.unlink()
        with self.assertRaisesRegex(ValueError, "missing .facts"):
            audit(self.folder, self.law)

    def test_old_contracts_still_need_the_same_questions_and_answer_forms(self):
        source = situations(self.source.read_text())
        record = self.folder / "old.law"
        record.write_text("# 3\n")
        contract = record.with_suffix(".contract")
        text = cases.contract([('3 (undecided) Is "3" known?', "open", "x()")]).replace("case1()", "case3()")
        contract.write_text(text)
        self.assertEqual(legacy(record, source), ["3"])
        for malformed in (text.replace("known", "new"), text.replace("not (x())", "not (y())")):
            contract.write_text(malformed)
            with self.assertRaisesRegex(ValueError, "stale claim"):
                legacy(record, source)


if __name__ == "__main__":
    unittest.main()
