"""Run with python3 -B tools/test_worlds.py. Fixtures use a stand-in engine."""
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import cases
import worlds


class Worlds(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.source = root / "tests" / "sample"
        self.bundles = root / "bundles"
        self.output = root / "several" / "levels" / "away" / "output"
        self.source.mkdir(parents=True)
        law = root / "draft" / "title"
        law.mkdir(parents=True)
        (law / "rules.law").write_text("נתון ידוע(אדם) פתוח\n")
        self.laws = {"title": law}
        locations = dict(BOOK=root / "book", LEXICON=root / "lexicon.txt")
        self.enterContext(patch.multiple(worlds, **locations))
        self.enterContext(patch.multiple(cases, **locations))
        self.enterContext(patch("worlds.titles", return_value={"title": "sample"}))
        self.cases = self.source / "cases.md"
        self.cases.write_text("".join(
            f'**{i}.** A situation.\n*Question:* Is "{i}" known?\n*Answer:* **{answer}.** A reason.\n\n'
            for i, answer in enumerate(["Yes", "Disputed", "Disputed", "Disputed", "No"], 1)))
        self.skips = self.source / "skips.txt"
        self.skips.write_text("5: Missing declaration.\n")
        self.pair = self.source / "group.facts"
        self.pair.write_text("# 1\nכן ידוע(דן)\n? ידוע(@דן)\n# 2\n? ידוע(@גל)\n"
                             "# 3\n? ידוע(@רן)\n# 4\n? ידוע(@עדן)\n")
        self.pair.write_bytes(self.pair.read_bytes().replace(b"\n", b"\r\n"))
        self.control = self.source / "own.more.facts"
        self.control.write_bytes("## Control\n# comment\nלא ידוע(דן)\n? no: ידוע(@דן)".encode())
        # Disputed cases are asked one at a time. The control is confirmed in one check.
        replies = ["loaded", "always", "never", "sometimes", "always", "verified case1 on 1 tuples in all admissible records"]
        with patch("cases.subprocess.run", side_effect=[CompletedProcess([], 0, v, "") for v in replies]):
            for path in (self.pair, self.control):
                _, failed = cases.run("title", path, self.laws)
                self.assertFalse(failed)
        self.enterContext(patch("subprocess.run", side_effect=AssertionError("unexpected engine invocation")))

    def pack(self):
        return worlds.pack(self.source, self.bundles, laws=self.laws)

    def render(self, key="sample"):
        return worlds.render(self.bundles, self.output, evidence=self.source, laws=self.laws, expected_id=key)

    def test_exact_roundtrip_and_separate_records(self):
        (self.source / "manual.parts").write_text("record own.more.law\n")
        (self.source / "group.answers.json").write_text("{}")
        first, second = self.pack()
        self.assertIn("=== group 2=no 3=open 4=yes\n", first.read_text())
        self.assertIn("=== own.more\n", second.read_text())
        # The bundles and written evidence suffice after the originals are gone.
        originals = {p.name: p.read_bytes() for p in self.source.iterdir()
                     if p.suffix in (".facts", ".law", ".contract")}
        for name in originals:
            (self.source / name).unlink()
        self.output.mkdir(parents=True)
        jobs = self.render()
        self.assertEqual([p.name for p in jobs], ["group.parts", "own.more.parts"])
        self.assertEqual(len(list(self.output.iterdir())), 8)
        for name, expected in originals.items():
            self.assertEqual((self.output / name).read_bytes(), expected)
        for manifest in jobs:
            words = manifest.read_text().split()
            self.assertEqual((manifest.parent / words[1]).resolve(), worlds.BOOK / "title" / "rules.law")
            self.assertEqual((manifest.parent / words[3]).resolve(), worlds.LEXICON)
            self.assertEqual(words[5], manifest.stem + ".law")
        self.assertTrue((self.source / "manual.parts").exists())

    def test_controls_without_numbered_cases(self):
        for path in [self.cases, self.skips, *self.source.glob("group.*")]:
            path.unlink()
        self.assertEqual(len(self.pack()), 1)
        self.assertEqual(len(worlds.render(self.bundles, self.output, laws=self.laws)), 1)

    def test_pack_rejects_missing_stale_or_orphaned_files(self):
        for suffix in (".law", ".parts", ".contract", ".facts"):
            path = self.pair.with_suffix(suffix)
            original = path.read_bytes()
            path.unlink()
            with self.assertRaises((OSError, ValueError)):
                self.pack()
            if suffix != ".facts":
                path.write_bytes(original + b"extra\n")
                with self.assertRaisesRegex(ValueError, "stale"):
                    self.pack()
            path.write_bytes(original)
        self.assertFalse(self.bundles.exists())

    def test_numbering_and_skips(self):
        for text in ("", "1: already tested\n5: missing\n"):
            self.skips.write_text(text)
            with self.assertRaisesRegex(ValueError, "Uncovered|skipped"):
                self.pack()
        self.assertFalse(self.bundles.exists())

    def test_duplicate_or_conflicting_output(self):
        path, _ = self.pack()
        copy = self.bundles / "copy.worlds"
        copy.write_bytes(path.read_bytes())
        with self.assertRaisesRegex(ValueError, "Duplicate stem"):
            self.render()
        copy.write_text(path.read_text().replace("=== group", "=== other"))
        with self.assertRaisesRegex(ValueError, "Repeated"):
            self.render()
        copy.unlink()
        manual = self.bundles / "group.parts"
        manual.touch()
        with self.assertRaisesRegex(ValueError, "collides"):
            self.render()
        manual.unlink()
        self.output.mkdir(parents=True)
        old = self.output / "group.law"
        old.write_text("old")
        with self.assertRaisesRegex(ValueError, "empty output"):
            self.render()
        self.assertEqual(old.read_text(), "old")

    def test_reject_malformed_or_unfrozen_records(self):
        path, _ = self.pack()
        original = path.read_text()
        with self.assertRaisesRegex(ValueError, "wrong test ID"):
            self.render("other")
        for bad in ["", "2=no 2=yes", "2=maybe", "1=no 2=no"]:
            path.write_text(original.replace("2=no", bad).replace("  ", " "))
            with self.assertRaises(ValueError):
                self.render()
        for bad in [original.replace(" title\n", " other\n"), original[:-4],
                    original.replace("=== group", "=== ../unsafe")]:
            path.write_text(bad)
            with self.assertRaises(ValueError):
                self.render()
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
