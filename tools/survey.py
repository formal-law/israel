#!/usr/bin/env python3
"""Where do the rules show the faults that revised laws had?

    survey.py             all laws, with a count of each sign
    survey.py --csv       the same as a table for sorting
    survey.py --passes    titles and words in their latest texts by revision level
    survey.py --passes --csv   all latest titles, shortest first, with signs
    survey.py LAW         one law: its files, its tests and what each sign refers to

It reads the last state of each law in publications/. A sign is a reason to look, and not a fault.
A law without signs can be wrong. inventory/revised.json says which laws were revised, and how far.
Tests count jobs selected by test.py across all editions. Each job counts once per law,
even when it reads the law more than once. The survey does not run the jobs.
"""
from collections import Counter, defaultdict
import csv
import json
from os.path import relpath
import re
import sys

from history import BOOK, EVENTS, ROOT
from test import latest

DAY = re.compile(r"(תאריך|יום|מועד)")
CASE = re.compile(r"(מקרה|תיק)$")
PASSED = re.compile(r"(^|_)(חלפו?|עברו?|תוך|בתוך|תום|בתום|טרם|לפני|אחרי|לאחר|במועד|בזמן|מועד|איחר|שנים|חודשים|ימים)(_|$)")
SIGNS = {
    "case": "a fact uses a case or file type. Check whether it distinguishes people, objects and events within the same case",
    "undated": "no input type name matched the survey date pattern. Check for timestamps, numeric dates, tax years and elapsed periods",
    "passed": "a fact without a day whose name speaks of time: a period has passed, a notice was in time",
    "or": "a fact with “or” in its name. The law may use the two sides apart",
    "always": "a conclusion without a day rests on a dated fact. It may hold before the fact and never end",
    "long": "a fact whose name has eight words or more. It may hold several conditions",
}


def read(source):
    inputs = re.findall(r"^נתון\s+([^\s(]+)\(([^)]*)\)", source, re.M)
    rules = [(m[1], m[2], m[3]) for m in re.finditer(r"^הגדרה\s+([^\s(]+)\(([^)]*)\)((?:\n[ \t]+.*)*)", source, re.M)]
    return inputs, rules


def signs(source):
    inputs, rules = read(source)
    kinds = {name: [part.split(":")[-1].strip() for part in fields.split(",")] for name, fields in inputs}
    dated = {name for name, fields in kinds.items() if any(DAY.search(field) for field in fields)}
    found = {
        "case": [name for name, fields in kinds.items() if any(CASE.search(field) for field in fields)],
        "undated": list(kinds) if kinds and not dated else [],
        "passed": [name for name in kinds if name not in dated and PASSED.search(name)],
        "or": [name for name in kinds if re.search("(^|_)או_", name)],
        "always": [name for name, fields, body in rules
                   if not DAY.search(fields) and any(call in dated for call in re.findall(r"([^\s()]+)\(", body))],
        "long": [name for name in kinds if len(name.split("_")) >= 8],
    }
    return len(kinds), len(rules), found


def chapter_book(unit):
    """Resolve a chapter or extract only when the matching receipt and assembly list it."""
    receipt = unit.parent.with_suffix(".slices.json")
    split = unit.parent / "split.json"
    if receipt.is_file() and split.is_file():
        info = json.loads(receipt.read_text())
        if unit.name in info.get("files", {}):
            cases = json.loads(split.read_text())["assemblies"].values()
            if any(unit.name in case["books"] for case in cases):
                return (receipt.parent / info["book"]).resolve()
    return unit


def references(path, parents=()):
    """Resolve each source at its declaring manifest and retain the chain of includes."""
    if not parents and path.name.endswith(".slices.json"):
        yield (path.parent / json.loads(path.read_text())["book"]).resolve(), ()
        return
    if path in parents:
        raise ValueError("Circular include: " + " -> ".join(relpath(p, ROOT) for p in (*parents, path)))
    chain = parents + (path,)
    for line in path.read_text().splitlines():
        words = line.partition("#")[0].split()
        if len(words) < 2:
            continue
        kind, file = words[:2]
        if kind == "include":
            yield from references((path.parent / file).resolve(), chain)
        elif kind in ("book", "library", "interpretation", "record"):
            source = (path.parent / file).resolve()
            if kind == "book" and source.parent.suffix == ".units":
                source = chapter_book(source)
            yield source, chain[1:]


def tests_by_law(folder, book, snapshots):
    """Index the jobs selected by test.py, with shared files only through their callers."""
    sources = {}
    for path in snapshots:
        name = path.parent.name
        sources[path.resolve()] = (name, path.parts[-4])
        sources[(book / name / "rules.law").resolve()] = (name, "latest")
    tests = defaultdict(lambda: defaultdict(set))
    for pattern in ("*/*.parts", "*/*.slices.json"):
        for job in folder.glob(pattern):
            if job.parent.name == "shared":
                continue
            for source, via in references(job):
                if source in sources:
                    name, edition = sources[source]
                    tests[name][job].add((edition, via))
    return tests


LEVELS = ("unrevised as a whole", "first approximation", "second approximation",
          "further readings pending", "two clean readings", "unknown")


def revision_level(name, revised):
    if name not in revised:  # Partial reviews are recorded separately in inventory/pilot.md.
        return "unrevised as a whole"
    status = revised[name]
    if status in ("first approximation", "second approximation"):
        return status
    match = re.fullmatch(r"every section; cases from the text; clean readings in a row: ([0-9]+)", str(status))
    if match:
        return "two clean readings" if int(match[1]) >= 2 else "further readings pending"
    return "unknown"


def passes(laws, revised, as_csv):
    rows = [(len((folder / "text.he.txt").read_text().split()), name, folder, revision_level(name, revised))
            for name, folder in laws.items()]
    if as_csv:
        from sections import TITLES
        ids = {name: entry[0] for name, entry in TITLES.items()} | json.loads(
            (ROOT / "inventory/mapping.json").read_text())["folders"]
        writer = csv.writer(sys.stdout)
        writer.writerow(["id", "edition", "words", "level", *SIGNS])
        for size, name, folder, level in sorted(rows):
            _, _, found = signs((folder / "rules.law").read_text())
            writer.writerow([ids[name], folder.parts[-3], size, level, *(len(found[s]) for s in SIGNS)])
        return
    counts, words = Counter(), Counter()
    for size, _, _, level in rows:
        counts[level] += 1
        words[level] += size
    print(f"{'Revision level':26}{'Titles':>8}{'Words':>12}")
    for level in LEVELS:
        print(f"{level:26}{counts[level]:8}{words[level]:12}")
    print(f"{'Total':26}{len(laws):8}{sum(words.values()):12}")
    print("“Unrevised as a whole” includes partial reviews. Word counts use each title’s latest text.")


def main():
    laws = latest()
    revised = json.loads((ROOT / "inventory/revised.json").read_text())
    if "--passes" in sys.argv[1:]:
        return passes(laws, revised, "--csv" in sys.argv)
    snapshots = list(EVENTS.glob("*/files/*/rules.law"))
    tests = tests_by_law(ROOT / "tests", BOOK, snapshots)
    editions = Counter(path.parts[-2] for path in snapshots)
    here = {path.parent.name for path in BOOK.glob("*/rules.law")}
    if len(sys.argv) > 1 and sys.argv[1] != "--csv":
        name = sys.argv[1]
        if name not in laws:
            sys.exit("No such law. Similar: " + ", ".join(sorted(law for law in laws if name in law)[:10]))
        facts, rules, found = signs((laws[name] / "rules.law").read_text())
        print(f"{name}\n{facts} facts, {rules} rules. Revised: {revised.get(name, 'no')}")
        print("Files, oldest first:")
        print(*(f"  {path.relative_to(ROOT)}" for path in sorted(EVENTS.glob(f"*/files/{name}/*"))), sep="\n")
        print("Tests:")
        for job, reads in sorted(tests[name].items()):
            labels = []
            for edition, via in sorted(reads):
                source = f"publications/{edition}"
                if edition == "latest":
                    source = f"lawbook-israel (--draft reads {laws[name].parts[-3]})"
                if via:
                    source += " via " + " -> ".join(relpath(path, ROOT) for path in via)
                labels.append(source)
            print(f"  {job.relative_to(ROOT)}  {', '.join(labels)}")
        for sign, names in found.items():
            if names:
                print(f"\n{sign}: {SIGNS[sign]}\n  " + ("all facts" if sign == "undated" else ", ".join(names)))
        return
    rows = []
    for name, folder in laws.items():
        if name in here:
            facts, rules, found = signs((folder / "rules.law").read_text())
            rows.append([name, facts, rules, editions[name], len(tests[name]), *(len(found[s]) for s in SIGNS), "yes" if name in revised else ""])
    heading = ["law", "facts", "rules", "editions", "tests", *SIGNS, "revised"]
    if "--csv" in sys.argv:
        csv.writer(sys.stdout).writerows([heading, *rows])
        return
    print(f"{len(rows)} laws, {sum(r[1] for r in rows)} facts, {sum(r[2] for r in rows)} rules. "
          f"{sum(r[4] == 0 for r in rows)} without tests, {sum(r[3] > 1 for r in rows)} with several editions, {len(revised)} revised")
    for i, sign in enumerate(SIGNS, 5):
        print(f"{sign:8}{sum(r[i] > 0 for r in rows):5} laws  {SIGNS[sign]}")


if __name__ == "__main__":
    main()
