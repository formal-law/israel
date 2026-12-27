"""Run with python3 -B tools/test_case_slices.py. No real legal records or engine."""
import json
import os
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import audit_cases
import case_slices
import cases
from test import digest


class Slices(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory())).resolve()
        self.repo = root / "repo"
        self.folder = self.repo / "tests" / "example"
        self.folder.mkdir(parents=True)
        self.scratch = root / "scratch.facts"
        self.events = self.repo / "publications"
        self.book = root / "book"
        self.lexicon = root / "lexicon.txt"
        for module in cases, audit_cases:
            self.enterContext(patch.multiple(module, BOOK=self.book, LEXICON=self.lexicon))
        self.enterContext(patch.multiple(case_slices, ROOT=self.repo, BOOK=self.book, EVENTS=self.events))
        (self.repo / "inventory").mkdir()
        (self.repo / "inventory/mapping.json").write_text('{"folders":{"title":"example","other":"different"}}')
        self.law = self.edition("current", "example", "דבר")
        self.earlier = self.edition("earlier", "earlier", "חפץ")
        (self.folder / "cases.md").write_text(
            "**1.** First.\n*Question:* First question?\n*Answer:* **Yes.** Secret.\n\n"
            "**2.** Second.\n*Question:* Second question?\n*Answer:* **Disputed.** Secret.\n")
        self.header = "# slice example.slices.json main\n"
        self.facts = "# 1\nכן ידוע(דן)\n? קיים(@בית)\n"
        self.scratch.write_text(self.header + self.facts)

    def edition(self, event, stem, kind):
        law = self.events / event / "files" / "title"
        law.mkdir(parents=True)
        units = self.folder / (stem + ".units")
        units.mkdir()
        shared = "נתון ידוע(אדם) פתוח\n"
        core = shared + "נתון אחר(נוסף) פתוח\n"
        main = f"נתון קיים({kind}) פתוח\n"
        rules = law / "rules.law"
        rules.write_text(core + main)
        for name, text in {"shared.law": shared, "core.law": core, "main.law": main,
                           "record.law": "", "original.contract": "Secret."}.items():
            (units / name).write_text(text)
        files = {p.name: digest(p) for p in units.iterdir()}
        assemblies = {key: dict(books=books, record="record.law", contract="original.contract")
                      for key, books in {"core": ["core.law"], "main": ["shared.law", "main.law"]}.items()}
        split = units / "split.json"
        split.write_text(json.dumps(dict(parts=list(assemblies), assemblies=assemblies)))
        book = rules if stem == event else self.book / "title" / "rules.law"
        info = dict(book=os.path.relpath(book, self.folder), rules=digest(rules), spec=digest(split), files=files)
        (self.folder / (stem + ".slices.json")).write_text(json.dumps(info))
        return law

    def generate(self, path, stem, answer=None):
        # Here "never" answers a disputed case, which is always asked. A yes confirmed in one check needs no question.
        if answer != "always":
            return self.run_cases(path, stem, answer, False, ["check", "ask"] if answer else ["check"])
        self.run_cases(path, stem, answer, True, ["verify"])
        return self.run_cases(path, stem, answer, False, ["verify", "check", "ask"])

    def run_cases(self, path, stem, answer, confirmed, expected):
        units = self.folder / (stem + ".units")
        books = [units / "shared.law", units / "main.law"]
        record = path.with_suffix(".law")

        def engine(command, **kwargs):
            manifest = command[2]
            self.assertEqual(manifest.read_text(),
                             "".join(f"book {book} lexicon {self.lexicon}\n" for book in books)
                             + f"book q.law\nrecord {record} lexicon {self.lexicon}\n")
            replies = dict(check="loaded", ask=answer, verify="verified case1 on 1 tuples" if confirmed else "")
            return CompletedProcess(command, 0, replies[command[1]], "")

        with patch("cases.subprocess.run", side_effect=engine) as run:
            lines, failed = cases.run("title", path, {"title": self.law})
        self.assertFalse(failed)
        self.assertEqual([call.args[0][1] for call in run.call_args_list], expected)
        relative = lambda p: os.path.relpath(p, path.parent)
        self.assertEqual(path.with_suffix(".parts").read_text(),
                         "".join(f"book {relative(b)} lexicon {relative(self.lexicon)}\n" for b in books)
                         + f"record {record.name} lexicon {relative(self.lexicon)}\n")
        self.assertNotIn("נוסף", record.read_text())
        self.assertIn("אדם = דן", record.read_text())
        return lines

    def test_blind_scratch_only_checks_selected_books(self):
        # Accessing the title's cases.md as text would fail even before the check.
        (self.folder / "cases.md").write_bytes(b"\xff")
        lines = self.generate(self.scratch, "example")
        self.assertEqual(lines, ["scratch.facts: 0 of 0 unexpected; loaded"])
        self.assertFalse(self.scratch.with_suffix(".contract").exists())
        self.assertNotIn("Secret", self.scratch.with_suffix(".law").read_text())

    def test_mixed_editions_check_original_claims_and_files(self):
        first = self.folder / "one.facts"
        first.write_text(self.header + self.facts)
        second = self.folder / "two.facts"
        second.write_text("\n# slice earlier.slices.json main\n" + self.facts.replace("# 1", "# 2"))
        self.generate(first, "example", "always")
        self.generate(second, "earlier", "never")
        self.assertIn("דבר = בית", first.with_suffix(".law").read_text())
        self.assertIn("חפץ = בית", second.with_suffix(".law").read_text())
        self.assertIn("2 situations, 1 yes, 0 no, 0 undecided, 1 disputed", audit_cases.audit(self.folder, self.law))
        for suffix, old, new in ((".parts", "earlier.units", "example.units"), (".parts", "shared.law", "core.law"),
                                 (".law", "חפץ", "דבר"), (".contract", "Second question?", "Changed?"),
                                 (".contract", "@בית", "@דן")):
            file = second.with_suffix(suffix)
            original = file.read_text()
            file.write_text(original.replace(old, new))
            with self.subTest(suffix=suffix, old=old), self.assertRaisesRegex(ValueError, "stale"):
                audit_cases.audit(self.folder, self.law)
            file.write_text(original)
        second.write_text(second.read_text().replace("# 2", "# 1"))
        self.generate(second, "earlier", "always")
        with self.assertRaisesRegex(ValueError, "duplicate case 1"):
            audit_cases.audit(self.folder, self.law)

    def test_invalid_headers_do_not_fall_back_to_whole_book(self):
        for header in ("# slice example.slices.json unknown\n", "# slice example.slices.json ../main\n",
                       "# slice ../example.slices.json main\n", "# slice /example.slices.json main\n",
                       self.header * 2, self.facts + self.header, "# slice example main\n"):
            self.scratch.write_text(header + self.facts)
            with self.subTest(header=header), self.assertRaises(ValueError):
                cases.run("title", self.scratch, {"title": self.law})

    def test_wrong_title_or_publication_even_with_identical_rules(self):
        other = self.law.parent / "other"
        other.mkdir()
        (other / "rules.law").write_bytes((self.law / "rules.law").read_bytes())
        with self.assertRaisesRegex(ValueError, "Missing"):
            cases.run("other", self.scratch, {"other": other})
        misplaced = self.folder.parent / "different" / "pair.facts"
        misplaced.parent.mkdir()
        misplaced.write_text(self.header + self.facts)
        with self.assertRaisesRegex(ValueError, "Wrong test folder"):
            cases.run("title", misplaced, {"title": self.law})
        receipt = self.folder / "example.slices.json"
        info = json.loads(receipt.read_text())
        for book in (self.book / "other" / "rules.law", self.law / "rules.law"):
            receipt.write_text(json.dumps(info | {"book": os.path.relpath(book, self.folder)}))
            with self.assertRaisesRegex(ValueError, "wrong title or edition"):
                cases.run("title", self.scratch, {"title": self.law})

    def test_stale_and_unsafe_files(self):
        units = self.folder / "example.units"
        for file in (units / "original.contract", units / "split.json", self.law / "rules.law"):
            original = file.read_bytes()
            file.write_bytes(original + b" ")
            with self.subTest(name=file.name), self.assertRaisesRegex(ValueError, "Stale"):
                case_slices.read(self.scratch, self.law)
            file.write_bytes(original)
        receipt = self.folder / "example.slices.json"
        original = receipt.read_text()
        info = json.loads(original)
        info["files"]["../bad.law"] = ""
        receipt.write_text(json.dumps(info))
        with self.assertRaisesRegex(ValueError, "unsafe"):
            case_slices.read(self.scratch, self.law)
        receipt.write_text(original)
        for file in (receipt, units / "main.law", units / "split.json"):
            target = self.scratch.parent / file.name
            file.rename(target)
            file.symlink_to(target)
            with self.subTest(name=file.name), self.assertRaisesRegex(ValueError, "linked"):
                case_slices.read(self.scratch, self.law)
            file.unlink()
            target.rename(file)


if __name__ == "__main__":
    unittest.main()
