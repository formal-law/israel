#!/usr/bin/env python3
"""Compare one title's packed worlds with all its existing facts and generated tests.

    python3 -B tools/check_worlds.py gift
    python3 -B tools/check_worlds.py gift --draft --engine cases-068-069 cases-074-074 own-special
    python3 -B tools/check_worlds.py gift --packed DIR --draft --all

The default checks files only. With --engine or --all, also run the original
and restored jobs uncached, using the released book unless given --draft.
Both must pass. Other jobs, including hand-written tests and slices, still
need tools/test.py. Disputed answers are frozen regression checks only.
"""
from argparse import ArgumentParser, RawDescriptionHelpFormatter
import json
from pathlib import Path
from subprocess import TimeoutExpired
import sys
from tempfile import TemporaryDirectory

import cases
from history import require
import test
import worlds


def book_for(job):
    """Resolve each reference independently of the renderer, as test.redirect does."""
    lines = [line.split(" ") for line in job.read_text().splitlines()]
    require(len(lines) == 2 and all(len(row) == 4 for row in lines)
            and [row[::2] for row in lines] == [["book", "lexicon"], ["record", "lexicon"]],
            f"{job.name}: unexpected manifest")
    paths = [word for row in lines for word in row[1::2]]
    require(all(not Path(word).is_absolute() for word in paths), f"{job.name}: expected relative paths")
    book, first, record, second = (test.reference(job, word) for word in paths)
    require(book and first == second == test.LEXICON.resolve() and record == job.with_suffix(".law").resolve(),
            f"{job.name}: unresolved or incorrect inputs")
    return book


def compare(original, restored):
    """Only the relative paths to the book and lexicon can change."""
    for suffix in (".facts", ".law", ".contract"):
        source = original.with_suffix(suffix)
        require(source.read_bytes() == restored.with_suffix(suffix).read_bytes(), f"{source.name} differs")
    require(book_for(original) == book_for(restored), f"{original.name} points to different books")

    # test.expect runs these queries as well as the contract. They are kept outside the pack.
    answers = original.with_suffix(".answers.json")
    if not answers.exists():
        return 0
    data = answers.read_bytes()
    queries = json.loads(data)
    require(isinstance(queries, dict), f"{answers.name}: expected a map of queries to answers")
    restored.with_suffix(".answers.json").write_bytes(data)
    return len(queries)


def run_pair(original, restored, place):
    results = []
    for job in (original, restored):
        try:
            test.whole(job, place)
            results.append("passed")
        except (ValueError, KeyError, OSError, TimeoutExpired) as error:
            results.append(f"failed ({error})")
    if results != ["passed", "passed"]:
        print(f"{original.name}: original {results[0]}, restored {results[1]}", file=sys.stderr)
        return False
    return True


def check(args, scratch):
    require(Path(args.id).name == args.id and args.id not in ("", "..", "shared"), "Expected a test folder ID")
    source = test.ROOT / "tests" / args.id
    originals = {p.stem: p.with_suffix(".parts") for p in sorted(source.glob("*.facts"))}
    require(originals, "No facts to compare")
    jobs = test.selected([args.id])
    require(set(originals.values()) <= set(jobs), "A facts file has no test job")
    names = list(originals) if args.all else args.engine
    require(len(set(names)) == len(names), "Duplicate world selection")
    for name in names:
        require(name in originals, f"No facts for world {name}")

    # Audit the originals even when checking a pack from an earlier run.
    laws = test.latest()
    fresh = scratch / "packed"
    worlds.pack(source, fresh, laws=laws)
    folder = scratch / "restored"
    rendered = worlds.render(args.packed or fresh, folder, evidence=source, laws=laws, expected_id=args.id)
    expected = {folder / p.name for p in originals.values()}
    require(set(rendered) == expected and len(rendered) == len(expected), "World names differ")
    require(set(folder.iterdir()) == {p.with_suffix(ext) for p in expected
                                      for ext in (".facts", ".law", ".parts", ".contract")},
            "Restored file names differ")
    evidence = source / "cases.md"
    answers = cases.written(evidence.read_text()) if evidence.exists() else None
    total = disputed = extra = 0
    for job in originals.values():
        extra += compare(job, folder / job.name)
        for _, _, questions in cases.parse(job.with_suffix(".facts").read_text(), answers):
            total += len(questions)
            disputed += sum(answer == "disputed" for _, answer, _ in questions)
    print(f"{args.id}: {len(originals)} worlds match, {total} claims ({disputed} disputed with frozen answers), "
          f"{extra} extra {'query' if extra == 1 else 'queries'}, {len(jobs) - len(originals)} other jobs excluded")
    if not names:
        print("Engine not run")
        return True

    place = (lambda path: test.drafted(path, laws)) if args.draft else None
    passed = sum(run_pair(originals[name], folder / originals[name].name, place) for name in names)
    mode = "draft" if args.draft else "released"
    print(f"{mode}: {passed} of {len(names)} selected worlds passed in both forms")
    return passed == len(names)


def main(argv=None):
    parser = ArgumentParser(description=__doc__, formatter_class=RawDescriptionHelpFormatter, allow_abbrev=False)
    parser.add_argument("id", metavar="ID")
    parser.add_argument("--packed", type=Path, metavar="DIR", help="compare an existing pack")
    engine = parser.add_mutually_exclusive_group()
    engine.add_argument("--engine", nargs="+", action="extend", default=[], metavar="WORLD",
                        help="run named worlds (file names without .facts)")
    engine.add_argument("--all", action="store_true", help="run every facts file of this title")
    parser.add_argument("--draft", action="store_true", help="run against publications/")
    args = parser.parse_args(argv)
    if args.draft and not (args.all or args.engine):
        parser.error("--draft requires --engine or --all")
    try:
        with TemporaryDirectory() as scratch:
            return not check(args, Path(scratch))
    except (OSError, ValueError, KeyError) as error:
        print(f"{args.id}: {error}", file=sys.stderr)
        return True


if __name__ == "__main__":
    raise SystemExit(main())
