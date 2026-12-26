"""Mutation checks on synthetic rules and manifests: python3 -B tools/test_weaken.py"""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
from subprocess import CompletedProcess, TimeoutExpired
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import weaken

RULES = '''הגדרה first()
  לפי "A #1" אם a() וגם b() וגם c() # או unused()
הגדרה second()
  לפי "B" אם d() או e()
הגדרה relay()
  לפי "C" אם first()
'''


class Selection(unittest.TestCase):
    def test_sample_is_repeatable_without_replacement_and_bounded(self):
        source = "".join(f'הגדרה r{i}()\n  לפי "{i}" אם a() וגם b()\n' for i in range(1000))
        with patch.object(weaken.Part, "remove", side_effect=AssertionError("copied rules while sampling")):
            chosen = weaken.select(source, sample=100, seed=21)
            self.assertEqual(len(set(chosen)), 100)
            self.assertEqual(chosen, weaken.select(source, sample=100, seed=21))
            self.assertNotEqual(chosen, weaken.select(source, sample=100, seed=22))
            self.assertEqual(weaken.select(RULES, sample=100), list(weaken.parts(RULES)))

    def test_again_uses_the_report_once(self):
        with TemporaryDirectory() as folder:
            report = Path(folder) / "report"
            chosen = weaken.select(RULES, stride="1/2")
            self.assertEqual(chosen, list(weaken.parts(RULES))[1::2])
            report.write_text("".join(part.label(RULES) + "\n" for part in chosen) +
                              "2 parts taken out by turns, 1 tests: 0 noticed, 2 not, 0 left rules that do not run\n")
            self.assertEqual(weaken.select(RULES, stride="1/2", again=report), chosen)
            self.assertEqual(weaken.select(RULES, sample=1, seed=21, again=report), chosen)
            with self.assertRaises(SystemExit):
                weaken.select(RULES.replace("b()", "new()"), again=report)

    def test_empty_output_is_not_a_completed_run(self):
        with TemporaryDirectory() as folder:
            report = Path(folder) / "report"
            summary = "2 parts taken out by turns, 1 tests: 2 noticed, 0 not, 0 left rules that do not run\n"
            for broken in ["", "interrupted", summary.replace("0 not,", "1 not,")]:
                report.write_text(broken)
                with self.assertRaises(SystemExit):
                    weaken.select(RULES, again=report)
            report.write_text(summary)
            self.assertEqual(weaken.select(RULES, again=report), [])

    def test_repeated_words_on_a_line_have_distinct_labels(self):
        source = RULES.replace("c()", "a() וגם z()")
        parts = list(weaken.parts(source))
        self.assertEqual(len(parts), 6)
        self.assertEqual(len({part.label(source) for part in parts}), len(parts))
        for part in parts:
            self.assertIn("# או unused()", part.remove(source))
            self.assertNotIn("unused", part.label(source))


class Engine(unittest.TestCase):
    def verify(self, code, status, reason=None):
        output = {"format": "law.verify/1", "status": status, "failure": {"reason": reason}}
        run = CompletedProcess([], code, json.dumps(output).encode(), b"contract failed at ...")
        with patch.object(weaken.subprocess, "run", return_value=run):
            return weaken.verify(Path("book.parts"), Path("a.contract"))

    def test_only_completed_results_count(self):
        self.assertEqual(self.verify(0, "verified"), "unnoticed")
        self.assertEqual(self.verify(2, "counterexample"), "noticed")
        self.assertEqual(self.verify(1, "error", "invalid"), "refused")
        for code, status in [(-9, "counterexample"), (1, "error"), (2, "verified"), (0, "error")]:
            with self.subTest(code=code), self.assertRaises(SystemExit):
                self.verify(code, status, "limit")
        with patch.object(weaken.subprocess, "run", side_effect=TimeoutExpired("law", 600)):
            with self.assertRaisesRegex(SystemExit, "Timed out"):
                weaken.verify(Path("book.parts"), Path("a.contract"))
        with patch.object(weaken.subprocess, "run", return_value=CompletedProcess([], 0, b"", b"")):
            with self.assertRaises(SystemExit):
                weaken.verify(Path("book.parts"), Path("a.contract"))


class Run(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        tests = root / "tests"
        shared = tests / "shared"
        published = root / "book" / "example"
        draft = root / "draft"
        for subfolder in (shared, tests / "examples", published, draft):
            subfolder.mkdir(parents=True)
        (published / "rules.law").write_text("published")
        (draft / "rules.law").write_text(RULES)
        (shared / "base.parts").write_text("book ../../book/example/rules.law\n")
        self.manifests = tests / "examples"
        (self.manifests / "a.parts").write_text("include ../shared/base.parts\n")
        (self.manifests / "a.contract").write_text("relay()")
        (self.manifests / "b.parts").write_text("book ../../draft/rules.law\n")
        (self.manifests / "b.contract").write_text("second()")
        for mock in (patch.multiple(weaken, ROOT=root, BOOK=published.parent),
                     patch.object(weaken, "latest", return_value={"example": draft}),
                     patch.dict(os.environ, JOBS="1")):
            mock.start()
            self.addCleanup(mock.stop)

    def test_one_baseline_and_only_affected_contracts(self):
        calls = []

        def trial(book, contract):
            [(rules, _)] = weaken.references(book)
            calls.append((contract.stem, rules.read_text()))
            return "unnoticed"

        output = StringIO()
        with patch.object(weaken, "verify", trial), patch.object(weaken, "redirect", wraps=weaken.redirect) as prepare:
            with redirect_stdout(output):
                weaken.main(["example", "--sample", "100", "--seed", "10"])
            self.assertEqual(prepare.call_count, 2)
        self.assertEqual(calls[:2], [("a", RULES), ("b", RULES)])
        self.assertEqual(calls[2:], [("a" if p.owner == "first" else "b", p.remove(RULES)) for p in weaken.parts(RULES)])
        self.assertIn("5 parts taken out by turns, 2 tests: 0 noticed, 5 not, 0 left", output.getvalue())

    def test_a_passing_contract_cannot_hide_a_refusal(self):
        (self.manifests / "b.contract").write_text("relay()")
        with patch.object(weaken, "verify", side_effect=["unnoticed", "refused"]):
            with self.assertRaisesRegex(SystemExit, "do not pass"):
                weaken.main(["example"])
        output = StringIO()
        with patch.object(weaken, "verify", side_effect=["unnoticed", "unnoticed", "unnoticed", "refused"]):
            with redirect_stdout(output):
                weaken.main(["example", "0/5"])
        self.assertIn("0 noticed, 0 not, 1 left", output.getvalue())


if __name__ == "__main__":
    unittest.main()
