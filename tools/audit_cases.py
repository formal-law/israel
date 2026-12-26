#!/usr/bin/env python3
"""Check that every situation in tests/ID/cases.md is accounted for exactly once.

    python3 -B tools/audit_cases.py [ID ...]     # default: all folders with cases.md
    python3 -B tools/audit_cases.py --syntax [ID ...]
    python3 -B tools/audit_cases.py --blind ID > questions.md

Before writing facts, --syntax checks numbering and parsing only. For a blind
reading, --blind prints just the numbered facts and questions. It requires
plain single-line facts and questions ending in a question mark. It omits all
other notes, including any conventions needed to read the situations.

Put one plain question under # N in a .facts file, or put "N: reason" on a
line in skips.txt beside cases.md. Keep the original situation in both cases.
Tests under ## have their own answers and do not count towards coverage.

A leading # slice NAME.slices.json ASSEMBLY selects one validated chapter
for that .facts file. Coverage is counted across all chapters and editions.

Checks the files written by cases.py without changing them or running the engine.
The older dismissal records have no .facts. Only their headings, questions
and answer forms can be compared. Disputed answers are regression tests only.
Use test.py --draft for the engine checks. Neither check establishes legal accuracy.
"""
import argparse
from collections import Counter
from itertools import zip_longest
import os
import re
import sys

import case_slices
import cases
from history import BOOK, ROOT, require
from test import LEXICON, latest


def situations(text):
    # written() returns a dictionary. Count headings independently so duplicates
    # and situations missed by its parser cannot disappear from the denominator.
    numbers = re.findall(r"^[ \t]*\*\*(\d+)", text, re.M)
    require(numbers, "cases.md has no numbered situations")
    answers = cases.written(text)
    for i, number in enumerate(numbers, 1):
        require(number == str(i), f"cases.md: expected number {i}, found {number}")
        require(number in answers and answers[number][0].strip(), f"cases.md: cannot parse case {number}")
    markers = re.findall(r"^[ \t]*\*(Question|Answer):\*", text, re.M)
    require(markers == ["Question", "Answer"] * len(numbers), "cases.md: need one question and answer per situation")
    labels = re.findall(r"^\*Answer:\* *\*\*(?:Yes|No|Undecided|Disputed)\.?\*\*", text, re.M)
    require(len(labels) == len(numbers), "cases.md: invalid answer label")
    return answers


def blind(text):
    """Select only the two allowed lines of each complete case. Never print a partial file."""
    answers = situations(text)
    pairs = re.findall(r"^\*\*(\d+)\.\*\*[ \t]+([^\n*]+)\n(?:[ \t]*\n)*"
                       r"\*Question:\*[ \t]+([^\n*]+\?)[ \t]*\n(?:[ \t]*\n)*"
                       r"\*Answer:\*", text, re.M)
    require(len(pairs) == len(answers), "cases.md: expected plain facts and a question on single lines")
    result = []
    for number, facts, question in pairs:
        facts = facts.strip()
        require(facts and question == answers[number][0], f"cases.md: check paragraphs in case {number}")
        for line in (facts, question):
            require(line.isprintable() and not re.search(r"\banswers?\b|\b(?:yes|no|undecided|disputed)(?:[.!]|$)", line, re.I),
                    f"cases.md: possible answer in case {number}")
        result.append(f"**{number}.** {facts}\n\n*Question:* {question}")
    return "\n\n".join(result)


def exclusions(path, answers):
    skips = {}
    if path.exists():
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if line.strip():
                number, _, reason = line.partition(":")
                require(number in answers and reason.strip(), f"{path.name}:{i}: expected case number: reason")
                require(number not in skips, f"{path.name}:{i}: duplicate skip {number}")
                skips[number] = reason.strip()
    return skips


def generated(path, text, answers, rules):
    records = cases.parse(text, answers, path.name)
    numbers = []
    for heading, _, asked in records:
        if heading.isdigit():
            require(heading in answers, f"{path.name}: unknown case {heading}")
            require(len(asked) == 1 and asked[0][0] != heading, f"{path.name}: case {heading} needs one question without an inline answer")
            numbers.append(heading)
    require(numbers == re.findall(r"^[ \t]*# *(\d+)[ \t]*$", text, re.M), f"{path.name}: use # for numbered cases")
    questions = [q for _, _, asked in records for q in asked]
    require(questions and all(q[2] for q in questions), f"{path.name}: missing question")
    require(len({q[0] for q in questions}) == len(questions), f"{path.name}: duplicate question label")

    record = path.with_suffix(".law")
    header = f"# Written by tools/cases.py from {path.name}. Change that file.\n"
    require(record.read_text() == header + cases.complete(rules, records), f"{record.name} is stale")

    # Each disputed claim may freeze any of the three engine answers. In every
    # rendering the label, expression and position must still match exactly.
    def render(choice):
        return cases.contract([(label, choice if answer == "disputed" else answer, expr)
                               for label, answer, expr in questions]).splitlines(True)

    contract = path.with_suffix(".contract")
    lines = contract.read_text().splitlines(True)
    for i, (actual, *allowed) in enumerate(zip_longest(lines, render("yes"), render("no"), render("open")), 1):
        require(actual in allowed, f"{contract.name}:{i}: missing or stale claim")
    return numbers


def legacy(record, answers):
    """The dismissal draft numbered definitions across files and tagged undecided answers."""
    numbers = re.findall(r"^# (\d+)$", record.read_text(), re.M)
    path = record.with_suffix(".contract")
    lines = path.read_text().splitlines()
    require(numbers and len(lines) == 2 * len(numbers), f"{path.name}: claims do not match {record.name}")
    for number, definition, claim in zip(numbers, lines[::2], lines[1::2]):
        require(number in answers, f"{record.name}: unknown case {number}")
        question, answer = answers[number]
        tag = {"open": " (undecided)", "disputed": " (disputed)"}.get(answer, "")
        question = question.replace('"', '""')
        prefix = f'  under "{number}{tag} {question}" if '
        expr = claim.removeprefix(prefix)
        if expr.startswith("across some record ("):
            form = "open" if re.fullmatch(r"across some record \((.+)\) and across some record \(not \(\1\)\)", expr) else None
        elif expr.startswith("not ("):
            form = "no" if expr.endswith(")") else None
        else:
            form = "yes"
        require(definition == f"define case{number}()" and claim.startswith(prefix) and expr.strip() and form
                and answer in (form, "disputed"),
                f"{path.name}: stale claim for case {number}")
    return numbers


def audit(folder, law):
    answers = situations((folder / "cases.md").read_text())
    skips = exclusions(folder / "skips.txt", answers)
    rules = (law / "rules.law").read_text()
    seen = {}
    sources = sorted(folder.glob("*.facts"))
    old = []
    for record in folder.glob("*.law"):
        if not record.with_suffix(".facts").exists():
            require(not record.read_text().startswith("# Written by tools/cases.py"), f"{record.name}: missing .facts")
            if folder.name == "il2000283" and record.name.startswith("cases-"):
                old.append(record)
    relative = lambda file: os.path.relpath(file, folder.resolve())
    lexicon = relative(LEXICON)
    for path in sources + sorted(old):
        if path.suffix == ".law":
            books = []
            numbers = legacy(path, answers)
        else:
            text, books = case_slices.read(path, law)
            selected = case_slices.declarations(books) if books else rules
            numbers = generated(path, text, answers, selected)
        books = books or [BOOK.resolve() / law.name / "rules.law"]
        manifest = ("".join(f"book {relative(book)} lexicon {lexicon}\n" for book in books)
                    + f"record {path.stem}.law lexicon {lexicon}\n")
        require(path.with_suffix(".parts").read_text() == manifest, f"{path.stem}.parts is stale")
        for n in numbers:
            require(n not in seen, f"{path.name}: duplicate case {n} (also in {seen.get(n)})")
            seen[n] = path.name
    for n in skips:
        require(n not in seen, f"case {n} is both tested and skipped")
    missing = sorted(answers.keys() - seen.keys() - skips.keys(), key=int)
    require(not missing, "uncovered cases: " + ", ".join(missing))
    count = Counter(answers[n][1] for n in seen)
    mode = " (legacy records)" if old else ""
    summary = (f"{len(answers)} situations{mode}, {count['yes']} yes, {count['no']} no, {count['open']} undecided, "
               f"{count['disputed']} disputed (regression only), {len(skips)} skipped")
    return "\n".join([summary, *(f"  skipped {n}: {reason}" for n, reason in skips.items())])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--syntax", action="store_true", help="check only cases.md and print counts")
    modes.add_argument("--blind", action="store_true", help="print only the numbered facts and questions of one law")
    parser.add_argument("ids", nargs="*", metavar="ID")
    args = parser.parse_args(argv)
    if args.blind and len(args.ids) != 1:
        parser.error("--blind needs exactly one test ID")
    sources = {path.parent.name: path for path in (ROOT / "tests").glob("*/cases.md")}
    if not (args.syntax or args.blind):
        names = case_slices.titles()
        laws = {names[name]: folder for name, folder in latest().items() if name in names}
    failed = False
    for key in args.ids or sorted(sources):
        try:
            require(key in sources, "missing cases.md")
            source = sources[key]
            if args.blind:
                print(blind(source.read_text()))
            elif args.syntax:
                print(f"{key}: {len(situations(source.read_text()))} situations")
            else:
                require(key in laws, "unknown test ID")
                print(f"{key}: {audit(source.parent, laws[key])}")
        except OSError as error:
            print(f"{key}: ERROR: {os.path.basename(error.filename)}: {error.strerror}", file=sys.stderr)
            failed = True
        except ValueError as error:
            print(f"{key}: ERROR: {error}", file=sys.stderr)
            failed = True
    return failed


if __name__ == "__main__":
    raise SystemExit(main())
