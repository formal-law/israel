"""Run with python3 -B tools/test_first_comparison.py. No engine or Git history needed."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import first_comparison as first


START, SNAPSHOT, HEAD = ("a" * 40, "b" * 40, "c" * 40)
BOOK = "../../../lawbook-israel/sample/rules.law"
PILOT = """| [Example](../tests/example/REVIEW.md) | 3 | 0 | 1 | 1 | 1 | bbbbbbbb |
| Total | 3 | 0 | 1 | 1 | 1 | |
"""
QUESTIONS = """**1.** A situation.
*Question:* A?
*Answer:* **Yes.** A reason.
**2.** Another.
*Question:* B?
*Answer:* **Disputed.** Two readings.
**3.** Last.
*Question:* C?
*Answer:* **No.** Unrepresented.
"""
SCORE = """cases-001-002.facts: expected yes, got open: 1 A?
cases-001-002.facts: disputed, now no: 2 (disputed) B?
cases-001-002.facts: 1 of 2 unexpected; 12 tuples
"""


class Comparison(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory()))
        self.run = self.root / "example"
        self.run.mkdir()
        (self.run / "start").write_text(START)
        (self.run / "score.log").write_text(SCORE)
        self.evidence = self.root / "saved.md"
        self.docs = {
            "cases.md": QUESTIONS,
            "skips.txt": "3: No suitable question.\n",
            "cases-001-002.facts": "# 1\n? a()\n# 2\n? b()\n",
            "cases-001-002.parts": f"book {BOOK}{first.LEX}\nrecord cases-001-002.law{first.LEX}\n",
            "cases-001-002.law": "# Written by tools/cases.py from cases-001-002.facts. Change that file.\n# 1\n# 2\n",
            "cases-001-002.contract": 'define case1()\n  under "1 A?" if a()\n'
                                      'define case2()\n  under "2 (disputed) B?" if not (b())\n',
        }
        self.editions = {rev: {"sample": {"old": "one", "second": "two"}} for rev in (START, SNAPSHOT)}
        self.git = self.enterContext(patch.object(first, "git", side_effect=self.fake_git))
        self.enterContext(patch.object(first, "files", return_value=self.docs))
        self.enterContext(patch.object(first, "editions", side_effect=self.editions.__getitem__))
        self.enterContext(patch.object(first, "title_for", return_value="sample"))

    def fake_git(self, command, *args):
        if command == "rev-parse":
            if args == ("HEAD",):
                return HEAD.encode()
            self.assertEqual(args[:2], ("--verify", "--end-of-options"))
            return {START + "^{commit}": START.encode(), START[:12] + "^{commit}": START.encode(),
                    SNAPSHOT[:8] + "^{commit}": SNAPSHOT.encode()}[args[2]]
        if command == "merge-base":
            return b""
        self.assertEqual(command, "show")
        return {HEAD + ":inventory/pilot.md": PILOT.encode(), HEAD + ":tests/example/cases.md": QUESTIONS.encode(),
                START + ":tests/example/cases.md": QUESTIONS.encode()}[args[0]]

    def generate(self, *args):
        with redirect_stdout(StringIO()) as output:
            first.main(["--logs", str(self.root), *map(str, args)])
        return output.getvalue()

    def test_round_trip_without_logs(self):
        (self.run / "engine.sha256").write_text("d" * 64)
        text = self.generate()
        self.assertIn("1 yes → open | 2 no | 3 | — | " + "d" * 64, text)
        self.assertNotIn("A situation", text)
        self.evidence.write_text(text)
        self.run.rename(self.root / "unavailable")
        self.assertEqual(self.generate("--previous", self.evidence), text)
        with redirect_stdout(StringIO()):
            first.main(["--check", str(self.evidence)])

    def test_reject_changed_and_misdirected_books(self):
        self.editions[SNAPSHOT]["sample"]["old"] = "changed"
        with self.assertRaisesRegex(ValueError, "rules changed"):
            first.verify_rule("example", START, SNAPSHOT, "../../publications/old/files/sample/rules.law", None, "sample")
        self.editions[SNAPSHOT]["sample"]["second"] = "changed"
        with self.assertRaisesRegex(ValueError, "rules changed"):
            self.generate()
        self.docs["cases-001-002.parts"] = self.docs["cases-001-002.parts"].replace("/sample/", "/other/")
        with self.assertRaisesRegex(ValueError, "another law"):
            self.generate()

    def test_previous_cannot_select_a_path_or_revision_option(self):
        text = self.generate()
        for old, new in [("example", "../other"), (START[:12], "--help"), (SNAPSHOT[:8], "HEAD~1")]:
            with self.subTest(new=new), self.assertRaises(ValueError):
                self.evidence.write_text(text.replace(old, new))
                self.git.reset_mock()
                self.generate("--previous", self.evidence)
            self.assertEqual(self.git.call_count, 2)  # HEAD and pilot only

    def test_oversized_dispute_is_only_a_failure(self):
        (self.run / "score.log").write_text(
            "cases-002-002.facts: 2 (disputed) B?: query needs 36 Boolean parameters, enumeration limit is 16\n")
        expected, labels = first.questions(QUESTIONS)
        differences, disputes, failures, summaries, files = first.from_log(self.run, expected, labels)
        self.assertEqual((differences, disputes, summaries), ({}, {}, {}))
        self.assertEqual(failures, {2: (36, 16)})
        self.assertEqual(files, {2: "cases-002-002.facts"})

    def test_failed_execution_and_incomplete_log_are_never_differences(self):
        for score in (SCORE + "cases-003-003.facts: unexpected error\n", SCORE.rsplit("cases-", 1)[0]):
            with self.subTest(score=score), self.assertRaises(ValueError):
                (self.run / "score.log").write_text(score)
                self.generate()


if __name__ == "__main__":
    unittest.main()
