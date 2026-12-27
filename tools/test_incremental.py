"""Run with python3 -B tools/test_incremental.py. Uses a temporary journal and a stand-in engine."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import test


class Incremental(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.cache = root / "cache"
        self.args = ["--cache", str(self.cache), "--draft"]
        self.folder = root / "tests" / "example"
        self.folder.mkdir(parents=True)
        self.job = self.folder / "example.parts"
        self.contract = self.job.with_suffix(".contract")
        self.contract.write_text("expect")
        self.record = self.folder / "record.law"
        self.record.write_text("facts")
        self.lexicon = root / "lexicon.txt"
        self.lexicon.write_text("words")
        self.book = root / "book" / "title" / "rules.law"
        self.draft = root / "events" / "first" / "files" / "title" / "rules.law"
        for path in (self.book, self.draft):
            path.parent.mkdir(parents=True)
            path.write_text("rules")
        self.job.write_text(f"book {self.book} lexicon {self.lexicon}\nrecord record.law\n")
        self.binary = root / "executable"
        self.binary.touch(mode=0o700)
        self.script = root / "test.py"
        self.script.touch()
        self.enterContext(patch.multiple(test, ROOT=root, EVENTS=root / "events", BOOK=root / "book",
                                         LEXICON=self.lexicon, LAW=self.binary, __file__=str(self.script)))
        self.law = self.enterContext(patch.object(test, "law", return_value="verified property on 1 tuples"))

    def cli(self, *args, status=0):
        self.law.reset_mock()
        output = StringIO()
        with patch.object(sys, "argv", ["test.py", *args]), redirect_stdout(output), redirect_stderr(output):
            with self.assertRaises(SystemExit) as caught:
                test.main()
        self.assertEqual(caught.exception.code, status, output.getvalue())
        return output.getvalue()

    def check(self, hits=0, status=0):
        output = self.cli(*self.args, status=status)
        self.assertIn(f"{hits} reused, {1 - hits} run", output)
        if hits:
            self.law.assert_not_called()
        return output

    def test_opt_in_only_and_corrupt_marker(self):
        self.cli("--draft")
        self.law.assert_called()
        self.assertFalse(self.cache.exists())
        self.cli("--cache", str(self.cache), status=2)
        self.check()
        self.check(hits=1)
        self.cli("--draft")
        self.law.assert_called()
        self.cli()
        self.law.assert_called()
        marker, = self.cache.iterdir()
        marker.write_text("truncated")
        self.check()
        self.law.assert_called()

    def test_script_wrapper_and_injected_library_disable_reuse(self):
        self.check()
        with patch.dict(os.environ, LD_PRELOAD="instrumentation.so"):
            self.assertIn("Cache disabled", self.cli(*self.args))
            self.law.assert_called()
        self.binary.write_text("#!/bin/sh\n")
        self.assertIn("Cache disabled", self.cli(*self.args))
        self.law.assert_called()

    def test_redirected_inputs_and_new_edition(self):
        self.check()
        for path in (self.job, self.lexicon, self.contract, self.record, self.book,
                     self.draft, self.binary, self.script):
            with self.subTest(name=path.name):
                path.write_bytes(path.read_bytes() + b"\n")
                self.check()
                self.law.assert_called()
                self.check(hits=1)
        later = test.EVENTS / "second" / "files" / "title" / "rules.law"
        later.parent.mkdir(parents=True)
        later.write_bytes(self.draft.read_bytes())
        self.check()
        with patch.dict(os.environ, LEAN_NUM_THREADS="12345"):
            self.check()
            self.check(hits=1)

    def test_nested_library_and_attached_contracts(self):
        shared = self.folder.parent / "shared"
        shared.mkdir()
        self.job.write_text("include ../shared/rules.parts\nrecord record.law\n")
        nested = shared / "rules.parts"
        child = shared / "child.parts"
        nested.write_text("include child.parts\n")
        child.write_text("use rules.lib as r expect rules@1\n")
        library = shared / "rules.lib"
        library.write_text("concept rules@1\nrules base.law\ncontract base.contract\nterms base.terms\n")
        files = [shared / ("base." + ext) for ext in ("law", "contract", "terms")]
        for path in files:
            path.touch()
        self.check()
        for path in [nested, child, library, *files]:
            path.write_text(path.read_text() + "\n")
            self.check()
            self.check(hits=1)
        files[0].unlink()
        self.check()
        self.check()
        self.law.assert_called()

    def test_added_answers_failure_and_removal(self):
        self.check()
        answers = self.job.with_suffix(".answers.json")
        self.law.return_value = "true"
        answers.write_text('{"query": true}')
        self.check()
        self.check(hits=1)
        answers.write_text('{"query": false}')
        for _ in range(2):
            self.assertIn("Different answer", self.check(status=1))
        answers.unlink()
        self.contract.unlink()
        self.assertIn("No expectations", self.check(status=1))

    def test_failures_do_not_mask_other_jobs_with_the_same_name(self):
        other = self.folder.parent / "second"
        other.mkdir()
        job = other / self.job.name
        job.write_text(f"record {self.record}\n")
        job.with_suffix(".contract").touch()
        self.contract.unlink()
        self.assertIn("0 reused, 2 run", self.cli(*self.args, status=1))
        self.assertIn("1 reused, 1 run", self.cli(*self.args, status=1))
        self.contract.touch()
        self.assertIn("1 reused, 1 run", self.cli(*self.args))
        self.assertIn("2 reused, 0 run", self.cli(*self.args))
        self.law.assert_not_called()

    def test_unknown_formats_always_run(self):
        for line in ("future new.file", "record\trecord.law", "book record.law using other.file"):
            self.job.write_text(line + "\n")
            self.check()
            self.check()
            self.law.assert_called()

    def test_no_publication_on_concurrent_edit(self):
        def replace_record(*_):
            replacement = self.folder / "other"
            replacement.write_bytes(self.record.read_bytes())
            replacement.replace(self.record)

        self.law.side_effect = replace_record
        self.cli(*self.args, status="Inputs changed during verification. Only unchanged jobs were saved. Run again.")
        self.assertFalse(list(self.cache.iterdir()))
        self.law.side_effect = None
        self.check()
        self.check(hits=1)

    def test_interrupted_run_keeps_the_jobs_that_finished(self):
        other = self.folder.parent / "second"
        other.mkdir()
        job = other / "later.parts"
        job.write_text(f"record {self.record}\n")
        job.with_suffix(".contract").touch()

        def interrupt(*args):
            if "later" in str(args):
                raise KeyboardInterrupt
            return "verified property on 1 tuples"

        self.law.side_effect = interrupt
        with patch.dict(os.environ, JOBS="1"), patch.object(sys, "argv", ["test.py", *self.args]):
            with self.assertRaises(KeyboardInterrupt):
                test.main()
            self.law.side_effect = None
            self.assertIn("1 reused, 1 run", self.cli(*self.args))

    def test_slice_checks_all_inputs_even_when_missing_from_receipt(self):
        self.job.unlink()
        receipt = self.folder / "edition.slices.json"
        units = self.folder / "edition.units"
        units.mkdir()
        spec = units / "split.json"
        part = units / "chapter.law"
        part.write_bytes(self.draft.read_bytes())
        extra = units / "other.law"
        extra.touch()
        case = dict(books=[part.name, "extract.law"], record="test.law", contract="test.contract")
        spec.write_text(json.dumps(dict(parts=["chapter"], assemblies={"chapter": case})))
        unlisted = [units / name for name in ["extract.law", "test.law", "test.contract"]]
        for path in unlisted:
            path.touch()
        receipt.write_text(json.dumps(dict(book=str(self.book), rules=test.digest(self.draft),
                                           spec=test.digest(spec), files={extra.name: test.digest(extra)})))
        self.check()
        for path in [*unlisted, self.lexicon, self.book, receipt]:
            path.write_text(path.read_text() + "\n")
            self.check()
            self.check(hits=1)
        for path in (part, extra, self.draft, spec):
            contents = path.read_bytes()
            path.write_bytes(contents + b"changed")
            self.check(status=1)
            path.write_bytes(contents)
        part.unlink()
        self.check(status=1)


if __name__ == "__main__":
    unittest.main()
