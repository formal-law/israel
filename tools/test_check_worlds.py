"""Run with python3 -B tools/test_check_worlds.py. No real engine or law files needed."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import cases
import check_worlds
import test
import worlds


class CheckWorlds(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory())).resolve()
        self.source = root / "tests" / "example"
        self.packed = root / "packed"
        self.source.mkdir(parents=True)
        self.release = root / "book" / "title" / "rules.law"
        self.draft = root / "events" / "latest" / "files" / "title" / "rules.law"
        for path in (self.release, self.draft):
            path.parent.mkdir(parents=True)
            path.write_text("נתון ידוע(אדם) פתוח\n")
        lexicon = root / "lexicon.txt"
        lexicon.touch()
        self.enterContext(patch.multiple(test, ROOT=root, EVENTS=root / "events"))
        for module in (cases, worlds, test):
            self.enterContext(patch.multiple(module, BOOK=root / "book", LEXICON=lexicon))
        self.enterContext(patch.object(worlds, "titles", return_value={"title": "example"}))
        (self.source / "cases.md").write_text(
            "**1.** First.\n*Question:* Known?\n*Answer:* **Yes.**\n\n"
            "**2.** Second.\n*Question:* Known?\n*Answer:* **Disputed.**\n")
        self.generate("pair", "# 1\nכן ידוע(דן)\n? ידוע(@דן)\n# 2\n? ידוע(@גל)\n", "always", "never")
        self.generate("own", "## Check\n? no: ידוע(@גל)")
        (self.source / "own.answers.json").write_text('{"query":true}')
        (self.source / "manual.parts").touch()
        (self.source / "old.slices.json").touch()
        self.engine = self.enterContext(patch.object(test, "law", return_value="true"))

    def generate(self, name, facts, *answers):
        path = self.source / (name + ".facts")
        path.write_text(facts)
        # A file with a disputed case is asked question by question. The other is confirmed in one check.
        said = ("loaded", *answers) if answers else ("verified case1 on 1 tuples",)
        replies = [CompletedProcess([], 0, answer, "") for answer in said]
        with patch("cases.subprocess.run", side_effect=replies):
            _, wrong = cases.run("title", path, test.latest())
        self.assertFalse(wrong)

    def cli(self, *args, failed=False):
        out = StringIO()
        with redirect_stderr(out), redirect_stdout(out):
            status = check_worlds.main(["example", *map(str, args)])
        self.assertEqual(status, failed, out.getvalue())
        return out.getvalue()

    def test_compare_without_engine(self):
        out = self.cli()
        self.assertIn("2 worlds match, 3 claims (1 disputed with frozen answers), 1 extra query", out)
        self.assertIn("2 other jobs excluded", out)
        self.assertIn("Engine not run", out)
        self.engine.assert_not_called()

    def test_same_rules_and_queries_both_times_while_temp_files_exist(self):
        for args, rules in [(("--draft", "--all"), self.draft), (("--all",), self.release)]:
            records, calls = [], []

            def law(action, job, *parameters):
                words = job.read_text().split()
                self.assertEqual(test.reference(job, words[1]), rules)
                record = test.reference(job, words[5])
                self.assertTrue(record.is_file())
                records.append(record)
                if action == "verify":
                    self.assertEqual(parameters, (record.with_suffix(".contract"),))
                if action == "ask":
                    self.assertEqual(parameters, ("query", "--json"))
                calls.append((record.name, action))
                return "true"

            self.engine.side_effect = law
            self.assertIn("2 of 2 selected worlds passed in both forms", self.cli(*args))
            for name in ("own.law", "pair.law"):
                self.assertEqual(calls.count((name, "verify")), 2)
                self.assertEqual(calls.count((name, "check")), 2)
            self.assertEqual(calls.count(("own.law", "ask")), 2)
            self.assertEqual({p.parent for p in records if p.exists()}, {self.source})
            self.assertEqual(len({p.parent for p in records}), 2)

    def test_bad_selection_cannot_run_a_subset(self):
        for name in ("missing", "manual", "pair"):
            self.cli("--engine", "pair", name, failed=True)
        self.engine.assert_not_called()

    def test_invalid_extra_expectations(self):
        (self.source / "own.answers.json").write_text("[]")
        self.assertIn("own.answers.json", self.cli("--all", failed=True))
        self.engine.assert_not_called()

    def test_failing_both_or_just_one_is_a_failure(self):
        self.engine.return_value = "false"
        out = self.cli("--engine", "own", failed=True)
        self.assertEqual(out.count("Different answer"), 2)
        self.engine.side_effect = ["", "", "", ValueError("wrong claim")]
        out = self.cli("--engine", "pair", failed=True)
        self.assertIn("original passed, restored failed", out)

    def test_packed_disputed_claim_cannot_follow_a_new_engine_answer(self):
        worlds.pack(self.source, self.packed, laws=test.latest())
        self.cli("--packed", self.packed)
        path = self.packed / "cases.worlds"
        path.write_text(path.read_text().replace("2=no", "2=yes"))
        out = self.cli("--packed", self.packed, "--all", failed=True)
        self.assertIn("pair.contract differs", out)
        self.engine.assert_not_called()

    def test_selected_run_still_checks_all_files(self):
        worlds.pack(self.source, self.packed, laws=test.latest())
        path = self.source / "own.facts"
        path.write_text(path.read_text() + "\n")
        out = self.cli("--packed", self.packed, "--engine", "pair", failed=True)
        self.assertIn("own.facts differs", out)
        path.write_text(path.read_text().replace("no:", "yes:"))
        self.assertIn("own.contract", self.cli("--engine", "pair", failed=True))
        self.engine.assert_not_called()

    def test_incomplete_pack_or_wrong_temporary_paths(self):
        worlds.pack(self.source, self.packed, laws=test.latest())
        (self.packed / "checks.worlds").unlink()
        self.assertIn("World names differ", self.cli("--packed", self.packed, "--all", failed=True))
        render = worlds.render

        def misdirect(*args, **kwargs):
            jobs = render(*args, **kwargs)
            jobs[0].write_text(jobs[0].read_text().replace("own.law", "pair.law"))
            return jobs

        with patch.object(worlds, "render", side_effect=misdirect):
            self.assertIn("incorrect inputs", self.cli("--all", failed=True))
        self.engine.assert_not_called()


if __name__ == "__main__":
    unittest.main()
