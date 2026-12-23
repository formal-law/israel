#!/usr/bin/env python3
"""Where do the rules show the faults that revised laws had?

    survey.py             all laws, with a count of each sign
    survey.py --csv       the same as a table for sorting
    survey.py LAW         one law: its files, its tests and what each sign refers to

It reads the last state of each law in publications/. A sign is a reason to look, and not a fault.
A law without signs can be wrong. inventory/revised.json says which laws were revised, and how far.
"""
from collections import Counter
import csv
import json
from pathlib import Path
import re
import sys

from history import BOOK, EVENTS, ROOT
from test import latest

DAY = re.compile(r"(תאריך|יום|מועד)")
CASE = re.compile(r"(מקרה|תיק)$")
PASSED = re.compile(r"(^|_)(חלפו?|עברו?|תוך|בתוך|תום|בתום|טרם|לפני|אחרי|לאחר|במועד|בזמן|מועד|איחר|שנים|חודשים|ימים)(_|$)")
SIGNS = {
    "case": "facts about an anonymous case. The rules cannot tell two people, things or events of one case apart",
    "undated": "no fact has a day, so nothing can be too early, too late or over",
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


def main():
    laws, tests = latest(), {}
    for path in (ROOT / "tests").glob("*/*"):
        if path.suffix in (".parts", ".json"):
            for name in set(re.findall(r"lawbook-israel/([^/\s\"]+)/rules\.law", path.read_text())):
                tests.setdefault(name, []).append(path)
    editions = Counter(path.parts[-2] for path in EVENTS.glob("*/files/*/rules.law"))
    revised = json.loads((ROOT / "inventory/revised.json").read_text())
    here = {path.parent.name for path in BOOK.glob("*/rules.law")}
    if len(sys.argv) > 1 and sys.argv[1] != "--csv":
        name = sys.argv[1]
        if name not in laws:
            sys.exit("No such law. Similar: " + ", ".join(sorted(law for law in laws if name in law)[:10]))
        facts, rules, found = signs((laws[name] / "rules.law").read_text())
        print(f"{name}\n{facts} facts, {rules} rules. Revised: {revised.get(name, 'no')}")
        print("Files, oldest first:")
        print(*(f"  {path.relative_to(ROOT)}" for path in sorted(EVENTS.glob(f"*/files/{name}/*"))), sep="\n")
        print("Tests:", *(f"  {path.relative_to(ROOT)}" for path in sorted(tests.get(name, []))), sep="\n")
        for sign, names in found.items():
            if names:
                print(f"\n{sign}: {SIGNS[sign]}\n  " + ("all facts" if sign == "undated" else ", ".join(names)))
        return
    rows = []
    for name, folder in laws.items():
        if name in here:
            facts, rules, found = signs((folder / "rules.law").read_text())
            rows.append([name, facts, rules, editions[name], len(tests.get(name, [])), *(len(found[s]) for s in SIGNS), "yes" if name in revised else ""])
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
