#!/usr/bin/env python3
"""List titles still awaiting their first whole-law revision.

    python3 -B tools/pass_queue.py                  # titles and latest words by route
    python3 -B tools/pass_queue.py --csv            # shortest first
    python3 -B tools/pass_queue.py lease il2000278  # CSV for selected pending IDs

Rerun after updating inventory/revised.json. A pilot comparison alone leaves
the title in the queue. Sliced tests take precedence over shared tests, then
edition count. Shared means a job reads several titles or runs from another
test folder. other_ids lists only titles loaded in the same job, including
revised ones. missing_editions lists publications no draft job reads.
terms flags dedicated forms or context. Lists are space separated.
No tests run here.
"""
from argparse import ArgumentParser, RawDescriptionHelpFormatter
from collections import Counter, defaultdict
import csv
import json
import re
import sys

from chapter_plan import jobs_per_edition
from first_comparison import ROW as PILOT_ROW
from history import BOOK, EVENTS, ROOT, require
from sections import TITLES
from survey import revision_level, tests_by_law
from test import latest

FIELDS = ("id", "edition", "words", "editions", "route", "test_folders", "other_ids",
          "missing_editions", "terms", "pilot")


def assignments():
    inventory = ROOT / "inventory"
    ids = {name: entry[0] for name, entry in TITLES.items()} | json.loads(
        (inventory / "mapping.json").read_text())["folders"]
    require(len(set(ids.values())) == len(ids), "Duplicate reader ID")
    revised = json.loads((inventory / "revised.json").read_text())
    pilot = {row[0] for row in re.findall(PILOT_ROW, (inventory / "pilot.md").read_text(), re.M)}
    laws = latest()
    require(laws.keys() <= ids.keys(), "Missing reader ID for a published title")

    snapshots = list(EVENTS.glob("*/files/*/rules.law"))
    editions = defaultdict(set)
    for path in snapshots:
        editions[path.parent.name].add(path.parts[-4])
    tests = tests_by_law(ROOT / "tests", BOOK, snapshots)
    readers = defaultdict(set)
    for name, jobs in tests.items():
        for job in jobs:
            readers[job].add(ids[name])

    for name, folder in laws.items():
        code = ids[name]
        level = revision_level(name, revised)
        require(level != "unknown", f"Unknown revision level for {code}")
        if level != "unrevised as a whole":
            continue
        edition = folder.parts[-3]
        jobs = tests[name]
        folders = {job.parent.name for job in jobs}
        others = {reader for job in jobs for reader in readers[job]} - {code}
        missing = editions[name] - jobs_per_edition(jobs, edition).keys()
        if not jobs:
            route = "untested"
        elif any(job.name.endswith(".slices.json") for job in jobs):
            route = "sliced"
        elif others or folders - {code}:
            route = "shared"
        else:
            route = "multiple" if len(editions[name]) > 1 else "single"
        terms = any((ROOT / "terms" / (code + suffix)).is_file() for suffix in (".forms", ".context"))
        yield dict(id=code, edition=edition, words=len((folder / "text.he.txt").read_text().split()),
                   editions=len(editions[name]), route=route, test_folders=" ".join(sorted(folders)),
                   other_ids=" ".join(sorted(others)), missing_editions=" ".join(sorted(missing)),
                   terms="yes" if terms else "no", pilot="yes" if code in pilot else "no")


def main(argv=None):
    parser = ArgumentParser(description=__doc__, formatter_class=RawDescriptionHelpFormatter)
    parser.add_argument("--csv", action="store_true", help="list assignments")
    parser.add_argument("ids", nargs="*", metavar="ID", help="list only these pending reader IDs")
    args = parser.parse_args(argv)
    try:
        rows = list(assignments())
    except ValueError as error:
        parser.error(str(error))
    if args.csv or args.ids:
        wanted = set(args.ids)
        missing = wanted - {r["id"] for r in rows}
        if missing:
            parser.error("IDs outside the queue: " + ", ".join(sorted(missing)))
        writer = csv.DictWriter(sys.stdout, FIELDS)
        writer.writeheader()
        for row in sorted(rows, key=lambda r: (r["words"], r["id"])):
            if not wanted or row["id"] in wanted:
                writer.writerow(row)
        return

    titles, words = Counter(), Counter()
    for row in rows:
        titles[row["route"]] += 1
        words[row["route"]] += row["words"]
    print(f"{'Route':12}{'Titles':>8}{'Latest words':>15}")
    for route in ("single", "multiple", "shared", "sliced", "untested"):
        print(f"{route:12}{titles[route]:8}{words[route]:15}")
    print(f"{'Total':12}{len(rows):8}{sum(words.values()):15}")
    print("Titles with editions lacking draft tests", sum(bool(r["missing_editions"]) for r in rows))


if __name__ == "__main__":
    main()
