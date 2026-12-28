#!/usr/bin/env python3
"""Look for open durations and ages tested against fixed thresholds in every edition.

    python3 -B tools/audit_measurements.py
    python3 -B tools/audit_measurements.py il2000601 il2001396
    python3 -B tools/audit_measurements.py --csv
    python3 -B tools/audit_measurements.py --all-units il2001063

Add a different duration for an unrelated event and ask the first question again.
A new number can become an alternative value even for a known measurement.

These are candidates for review. Some facts genuinely allow several values.
One constraint can cover several measurements. Only simple count bounds on a
single fact are recognized here. Check the object, event and unit before adding
a bound, and keep missing measurements open. The screen uses names, the last
argument and a positive witness on one clause line. It can miss other spellings,
arithmetic and indirect tests. Use --all-units to include dates, amounts and
other sorts in the same threshold search. It still skips simple count bounds.
Also test missing evidence in bounded relations. Uniqueness alone cannot
make a value above the threshold possible when the roster lacks one.
"""
import argparse
import csv
import json
from pathlib import Path
import re
import sys

from sections import TITLES

ROOT = Path(__file__).resolve().parents[1]
OPEN = re.compile(r"נתון\s+(\w+)\s*\(([^()]*)\)\s+פתוח\b")
DURATION = re.compile(
    r"(^|_)(גיל|גילו|משך|תקופה|תקופת|שנים|שנות|שנתיים|חודשים|חודשי|שבועות|"
    r"ימים|ימי|שעות|דקות|שניות|רבעונים)(_|$)")
NUMBER = re.compile(r"(^|_)(מספר|מנין|מניין|כמות)(_|$)")
COUNT = re.compile(
    r"\bמספר\s+(\w+)\s*:\s*(\w+)\s*\(\s*(\w+)\s*\(([^()]*)\)\s*\)"
    r"\s*(?:(?:<=|=)\s*1|<\s*2)\b")
BIND = re.compile(r"\b(?:(אינו|כל)\s+)?(עבור|קיים)\s+(\w+\s*:\s*\w+(?:\s*,\s*\w+\s*:\s*\w+)*)")
FIELD = re.compile(r"(\w+)\s*:\s*(\w+)")
CALL = re.compile(r"\b(\w+)\s*\(([^()]*)\)")
COMPARE = re.compile(r"\b(\w+)\s*(?:[<>]=?|=)\s*(\w+)\b")


def witnesses(text):
    """Limit a witness to its own clause even when a later clause reuses its name."""
    for match in BIND.finditer(text):
        negative, binder, fields = match.groups()
        if negative:
            continue
        body = text[match.end():].lstrip()
        if binder == "קיים" and body.startswith("("):
            depth = 0
            for index, char in enumerate(body):
                depth += (char == "(") - (char == ")")
                if not depth:
                    body = body[1:index]
                    break
        yield FIELD.findall(fields), body


def candidates(source, *, all_units=False):
    """Yield one pair of 1-based declaration and use lines per matched fact and clause."""
    facts, bounded, clauses = {}, set(), []
    for line, raw in enumerate(source.splitlines(), 1):
        text = raw.strip()
        if match := OPEN.match(text):
            name, fields = match.groups()
            kind = fields.split(",")[-1].split(":")[-1].strip()
            if all_units or DURATION.search(kind) or (NUMBER.search(kind) and DURATION.search(name)):
                facts[name] = line, kind
        elif text.startswith("הנחה "):
            for var, kind, name, args in COUNT.findall(text.partition("#")[0]):
                parts = [item.strip() for item in args.split(",")]
                # Counting a key or bounding one particular object leaves other values open.
                if parts[-1] == var and len(set(parts)) == len(parts) and all(p.isidentifier() for p in parts):
                    bounded.add((name, kind))
        elif text.startswith("לפי ") and ":" in text:
            clauses.append((line, text))

    for name, kind in bounded:
        if name in facts and facts[name][1] == kind:
            del facts[name]
    if not facts:
        return
    for line, raw in clauses:
        text = re.sub(r'"[^"]*"', '', raw).partition("#")[0]
        used = set()
        for fields, body in witnesses(text):
            compared = {b if a.isdecimal() else a for a, b in COMPARE.findall(body)
                        if a.isdecimal() != b.isdecimal()}
            if not compared:
                continue
            for name, args in CALL.findall(body):
                if name in facts:
                    declaration, kind = facts[name]
                    var = args.split(",")[-1].strip()
                    if var in compared and (var, kind) in fields:
                        used.add(declaration)
        for declaration in sorted(used):
            yield declaration, line


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ids", metavar="ID", nargs="*", help="show candidate lines for these reader IDs")
    parser.add_argument("--csv", action="store_true", help="one row per declaration and use")
    parser.add_argument("--all-units", action="store_true", help="include other sorts such as amounts and percentages")
    args = parser.parse_args(argv)
    ids = {name: item[0] for name, item in TITLES.items()}
    ids.update(json.loads((ROOT / "inventory/mapping.json").read_text())["folders"])
    editions = []
    for path in (ROOT / "publications").glob("*/files/*/rules.law"):
        if path.parent.name not in ids:
            parser.error("Missing reader ID for a publication")
        editions.append((ids[path.parent.name], path))
    selected = set(args.ids)
    unknown = selected - {name for name, _ in editions}
    if unknown:
        parser.error("Unknown reader ID " + ascii(sorted(unknown)[0]))
    if selected:
        editions = [(name, path) for name, path in editions if name in selected]

    rows = []
    for name, path in editions:
        edition = path.parts[-4].encode("ascii", "backslashreplace").decode()
        rows.extend((name, edition, decl, use) for decl, use in candidates(path.read_text(), all_units=args.all_units))
    rows.sort()
    if args.csv:
        writer = csv.writer(sys.stdout)
        writer.writerow(("id", "edition", "declaration", "use"))
        writer.writerows(rows)
        return

    facts = {}
    for name, edition, declaration, use in rows:
        facts.setdefault((name, edition, declaration), []).append(str(use))

    def count(n, noun):
        return f"{n} {noun}" + ("" if n == 1 else "s")

    titles = len({row[0] for row in rows})
    print(f"{count(len(editions), 'edition')} scanned. {count(len(facts), 'candidate declaration')} "
          f"in {count(titles, 'title')}. {count(len(rows), 'use')}.")
    if selected:
        for (name, edition, declaration), uses in facts.items():
            print(f"{name}  {edition}  declaration {declaration}  uses {', '.join(uses)}")
    else:
        print("Pass reader IDs for line numbers or --csv for all candidates.")


if __name__ == "__main__":
    main()
