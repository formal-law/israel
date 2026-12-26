#!/usr/bin/env python3
"""Pack generated tests or rebuild them in an empty folder, without running the engine.

    python3 -B tools/worlds.py pack tests/ID BUNDLES
    python3 -B tools/worlds.py render BUNDLES OUTPUT --evidence tests/ID

Keep cases.md, skips.txt, independent .answers.json, manual and historical
fixtures separately. Evidence defaults to the folder of the bundles.

A UTF-8 bundle starts with "worlds 1 ID LAW". Each "=== STEM [N=yes ...]"
starts a separate record. N is a disputed case number with its frozen answer.
Lines starting with === are reserved. One LF before each separator belongs
to the format, so a record keeps its exact final newline or lack of one.
An empty === line ends the bundle. Each file can be split at record boundaries
by repeating the header and terminator.
"""
import argparse
from collections import defaultdict
import json
import os
from pathlib import Path
import re
import sys

import audit_cases
import cases
from history import BOOK, ROOT, require
from sections import TITLES
from test import LEXICON, latest


def titles():
    return ({name: value[0] for name, value in TITLES.items()}
            | json.loads((ROOT / "inventory/mapping.json").read_text())["folders"])


def manifest(folder, name, stem):
    relative = lambda file: os.path.relpath(file, folder.resolve())
    book = relative(BOOK.resolve() / name / "rules.law")
    lexicon = relative(LEXICON)
    require(not re.search(r"[\s#]", book + lexicon), f"{stem}: unsupported reference path")
    return (f"book {book} lexicon {lexicon}\n"
            f"record {stem}.law lexicon {lexicon}\n")


def read(path):
    require(not path.is_symlink(), f"{path.name}: unexpected link")
    return path.read_bytes().decode("utf-8")


def write(folder, files):
    folder.mkdir(parents=True, exist_ok=True)
    require(not folder.is_symlink() and not any(folder.iterdir()), "Use an empty output folder")
    for name, text in files.items():
        with (folder / name).open("xb") as out:
            out.write(text.encode("utf-8"))


class Title:
    """Coverage is shared across bundles. Each record gets its own facts and claims."""

    def __init__(self, key, evidence, laws):
        laws = latest() if laws is None else laws
        # The shared civil folder holds generated tests for keepers.
        names = [name for name, code in titles().items()
                 if code == ("keepers" if key == "civil" else key) and name in laws]
        require(len(names) == 1, f"{key}: expected one canonical law")
        self.name = names[0]
        self.rules = read(laws[self.name] / "rules.law")
        source = evidence / "cases.md"
        self.answers = audit_cases.situations(read(source)) if source.exists() else {}
        self.seen = set(audit_cases.exclusions(evidence / "skips.txt", self.answers))
        self.stems = set()
        if key == "il2000283":
            # Numbered dismissal records predate .facts and stay in place.
            for path in evidence.glob("cases-*.law"):
                if not path.with_suffix(".facts").exists():
                    for number in audit_cases.legacy(path, self.answers):
                        self.claim(number)

    def claim(self, number):
        require(number not in self.seen, f"Repeated or skipped case {number}")
        self.seen.add(number)

    def check(self):
        missing = self.answers.keys() - self.seen
        require(not missing, "Uncovered cases: " + ", ".join(sorted(missing, key=int)))

    def record(self, folder, stem, text, pins=None):
        """Read frozen decisions from the original contract only while packing."""
        require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", stem), f"Invalid stem {stem!r}")
        require(stem.casefold() not in self.stems, f"Duplicate stem {stem}")
        self.stems.add(stem.casefold())
        require(not re.search(r"^===", text, re.M), f"{stem}: reserved separator")
        name = stem + ".facts"
        parts = cases.parse(text, self.answers, name)
        original = read(folder / (stem + ".contract")) if pins is None else None
        claims, numbers, frozen = [], [], {}
        for heading, _, questions in parts:
            if heading.isdigit():
                require(heading in self.answers and len(questions) == 1 and questions[0][0] != heading,
                        f"{name}: case {heading} needs one question without an inline answer")
                self.claim(heading)
                numbers.append(heading)
            for label, answer, expression in questions:
                if answer == "disputed":
                    if original is not None:
                        choices = [v for v in ("yes", "no", "open") if original.startswith(
                            cases.contract(claims + [(label, v, expression)]))]
                        require(len(choices) == 1, f"{stem}.contract: stale claim for case {heading}")
                        answer = choices[0]
                    else:
                        require(heading in pins, f"{name}: missing frozen answer for {heading}")
                        answer = pins[heading]
                    frozen[heading] = answer
                claims.append((label, answer, expression))
        require(pins is None or frozen == pins, f"{name}: unexpected frozen answer")
        require(numbers == re.findall(r"^[ \t]*# *(\d+)[ \t]*\r?$", text, re.M), f"{name}: bad case heading")
        require(claims and all(q[2] for q in claims), f"{name}: missing question")
        require(len({q[0] for q in claims}) == len(claims), f"{name}: duplicate question")
        header = f"# Written by tools/cases.py from {name}. Change that file.\n"
        files = {name: text, stem + ".law": header + cases.complete(self.rules, parts),
                 stem + ".parts": manifest(folder, self.name, stem),
                 stem + ".contract": cases.contract(claims)}
        return files, frozen, bool(numbers)


def pack(source, destination, *, laws=None):
    """Validate a tests/ID directory. Return the new bundle paths."""
    require(not any(source.glob("*.worlds")), "Already contains bundles")
    sources = sorted(source.glob("*.facts"))
    require(sources, "No .facts files")
    title = Title(source.name, source, laws)
    for path in source.glob("*.law"):
        if not path.with_suffix(".facts").exists():
            require(not read(path).startswith("# Written by tools/cases.py"), f"{path.name}: missing .facts")
    groups = defaultdict(list)
    for path in sources:
        text = read(path)
        files, pins, numbered = title.record(source, path.stem, text)
        for name, expected in files.items():
            require(read(source / name) == expected, f"{name}: stale or conflicting companion")
        choices = "".join(f" {n}={answer}" for n, answer in pins.items())
        groups["cases" if numbered else "checks"].append(f"=== {path.stem}{choices}\n{text}\n")
    title.check()
    header = f"worlds 1 {source.name} {title.name}\n"
    bundles = {group + ".worlds": header + "".join(rows) + "===\n" for group, rows in groups.items()}
    write(destination, bundles)
    return sorted(destination / name for name in bundles)


def render(source, destination, *, evidence=None, laws=None, expected_id=None):
    """Rebuild every world and return its manifest path in the new directory."""
    bundles = sorted(source.glob("*.worlds"))
    require(bundles, "No .worlds files")
    occupied = {p.name.casefold() for p in source.iterdir()}
    evidence = evidence or source
    if expected_id is None and evidence.resolve().parent == ROOT / "tests":
        expected_id = evidence.name
    files, title = {}, None
    for path in bundles:
        header, *blocks = read(path).split("\n===")
        match = re.fullmatch(r"worlds 1 ([\w-]+) (\S+)", header)
        require(match and len(blocks) > 1 and blocks.pop() == "\n", f"{path.name}: invalid bundle")
        if title is None:
            key = match[1]
            require(expected_id is None or key == expected_id, f"{path.name}: wrong test ID")
            title = Title(key, evidence, laws)
        require((key, title.name) == match.groups(), f"{path.name}: wrong ID or law")
        for block in blocks:
            heading, newline, text = block.partition("\n")
            require(newline and re.fullmatch(r" \S+(?: [1-9][0-9]*=(?:yes|no|open))*", heading),
                    f"{path.name}: invalid separator")
            stem, *choices = heading.split()
            pins = dict(pair.split("=") for pair in choices)
            require(len(pins) == len(choices), f"{stem}: duplicate frozen answer")
            outputs, _, _ = title.record(destination, stem, text, pins)
            for name in outputs:
                require(name.casefold() not in occupied, f"{name}: collides with a source file")
            files.update(outputs)
    title.check()
    write(destination, files)
    return sorted(destination / name for name in files if name.endswith(".parts"))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["pack", "render"])
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--evidence", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.action == "pack":
            require(args.evidence is None, "Only render takes --evidence")
            result = pack(args.source, args.destination)
        else:
            result = render(args.source, args.destination, evidence=args.evidence)
        print(f"{len(result)} {'bundles' if args.action == 'pack' else 'records'}")
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
