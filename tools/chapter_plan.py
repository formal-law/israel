#!/usr/bin/env python3
"""Plan edits to a law using its actual draft tests, before changing rules or slices.

    python3 -B tools/chapter_plan.py il2000278 il2000851 il2000613
    python3 -B tools/chapter_plan.py --estimate il2000851

Line ranges refer to rules.law in each publication. "Also in" lists other
assemblies loading any of the part's lines, even through an extract. These
are file dependencies. New grounds or legal references may require more tests.
Checks count contract definitions and answer queries. Nodes come from law
estimate for the existing record. Run test.py --draft to check the answers.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from contextlib import nullcontext
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from history import BOOK, EVENTS, ROOT, require
from sections import TITLES
from survey import tests_by_law
from test import LEXICON, digest, drafted, latest, law, redirect


def jobs_per_edition(jobs, current):
    """Keep pinned historical jobs and resolve latest just as test.py --draft does."""
    tests = defaultdict(set)
    for job, reads in jobs.items():
        for edition, _ in reads:
            tests[current if edition == "latest" else edition].add(job)
    return tests


def split_plan(receipt, rules):
    """Identify owners of reused lines, including every candidate for duplicate lines."""
    info = json.loads(receipt.read_text())
    folder = receipt.parent / (receipt.name.removesuffix(".slices.json") + ".units")
    spec = folder / "split.json"
    require(digest(rules) == info["rules"] and digest(spec) == info["spec"], "Stale rules or split.json")
    layout = json.loads(spec.read_text())
    parts, assemblies = layout["parts"], layout["assemblies"]
    require(set(parts) == set(assemblies) and len(parts) == len(assemblies), "Check parts and assemblies")
    used = {name for a in assemblies.values() for name in [*a["books"], a["record"], a["contract"]]}
    require(used <= info["files"].keys(), "Receipt omits an assembly file")
    for name, expected in info["files"].items():
        require(digest(folder / name) == expected, f"Stale receipt for {name}")
    files = {part + ".law": part for part in parts}
    chunks = {part: (folder / name).read_bytes() for name, part in files.items()}
    source = rules.read_bytes()
    require(b"".join(chunks.values()) == source, "The parts do not reproduce the draft")
    start, spans, owners = 1, {}, defaultdict(set)
    for part, chunk in chunks.items():
        require(chunk and (part == parts[-1] or chunk.endswith(b"\n")), f"Check whole lines in {part}")
        lines = chunk.splitlines()
        spans[part] = (start, start + len(lines) - 1)
        start += len(lines)
        for line in lines:
            owners[line].add(part)

    also, extracts = {part: set() for part in parts}, {}
    for part, case in assemblies.items():
        require(case["books"].count(part + ".law") == 1, f"Missing or repeated {part}.law")
        for name in case["books"]:
            if name in files:
                if files[name] != part:
                    also[files[name]].add(part)
                continue
            if name not in extracts:
                following = iter(source.splitlines())
                counts = Counter()
                for line in (folder / name).read_bytes().splitlines():
                    if line.strip():
                        require(line in following, f"{name} is not an ordered extract")
                        counts.update(owners[line])
                extracts[name] = counts
            for owner in extracts[name]:
                if owner != part:
                    also[owner].add(part)
    return folder, assemblies, spans, also, extracts


def checks(contract):
    return len(re.findall(r"^\s*define\s+", contract.read_text(), re.M))


def nodes(manifest):
    result = re.search(r"(\d+) expression nodes", law("estimate", manifest))
    require(result, "Cannot read law estimate")
    return result[1]


def report(test, rules, place, estimate):
    print(f"  {test.relative_to(ROOT)}")
    with (TemporaryDirectory() if estimate else nullcontext()) as tmp:
        if test.suffix == ".parts":
            contract, answers = test.with_suffix(".contract"), test.with_suffix(".answers.json")
            total = checks(contract) if contract.exists() else 0
            if answers.exists():
                total += len(json.loads(answers.read_text()))
            size = f", {nodes(redirect(test, tmp, place))} nodes" if estimate else ""
            print(f"    whole book, {total} check{'s' if total != 1 else ''}{size}")
            return
        folder, assemblies, spans, also, extracts = split_plan(test, rules)
        print("    part  lines  checks" + ("  nodes" if estimate else "") + "  also in")
        for part, (first, last) in spans.items():
            case = assemblies[part]
            size = ""
            if estimate:
                manifest = Path(tmp) / "unit.parts"
                manifest.write_text("".join(f"book {folder / name} lexicon {LEXICON}\n" for name in case["books"])
                                    + f"record {folder / case['record']} lexicon {LEXICON}\n")
                size = f"  {nodes(manifest)}"
            print(f"    {part}  {first}-{last}  {checks(folder / case['contract'])}{size}  {', '.join(sorted(also[part])) or '-'}")
        for name, counts in extracts.items():
            uses = [p for p, case in assemblies.items() if name in case["books"]]
            print(f"    {name} in {', '.join(uses)} loads lines from " +
                  ", ".join(f"{part} ({counts[part]})" for part in spans if part in counts))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="+", metavar="ID")
    parser.add_argument("--estimate", action="store_true", help="run law estimate on each assembly")
    args = parser.parse_args()
    folders = json.loads((ROOT / "inventory/mapping.json").read_text())["folders"]
    names = {details[0]: name for name, details in TITLES.items()} | {code: name for name, code in folders.items()}
    laws = latest()

    def place(path):
        return drafted(path, laws)

    try:
        snapshots = sorted(EVENTS.glob("*/files/*/rules.law"))
        tests = tests_by_law(ROOT / "tests", BOOK, snapshots)
        editions = defaultdict(list)
        for rules in snapshots:
            editions[rules.parent.name].append(rules)
        for code in args.ids:
            require(code in names, f"Unknown law ID {code}")
            name = names[code]
            require(editions[name], f"No publication for {code}")
            jobs = jobs_per_edition(tests[name], laws[name].parts[-3])
            for rules in editions[name]:
                edition = rules.parts[-4]
                print(f"{code}  {edition}  {len(rules.read_bytes().splitlines())} lines")
                if not jobs[edition]:
                    print("  No draft test found for this edition")
                for test in sorted(jobs[edition]):
                    report(test, rules, place, args.estimate)
    except (OSError, KeyError, ValueError, subprocess.TimeoutExpired) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
