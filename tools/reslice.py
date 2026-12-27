#!/usr/bin/env python3
"""Rebuild the rules of a sliced law from its parts and refresh the receipt.

    python3 -B tools/reslice.py ID          # latest edition
    python3 -B tools/reslice.py ID STEM     # the edition named by STEM.slices.json
    python3 -B tools/reslice.py ID --sync   # also rebuild the extracts other parts load
    python3 -B tools/reslice.py ID --sync --check PART PART     # then test only these assemblies

Edit tests/ID/STEM.units/PART.law, then run this. It joins the parts in the order
of split.json into the draft rules.law and records the new digests. An extract is a
book named PART-deps.law or similar that is not itself a part. With --sync each extract
keeps its names, drops the ones that are gone, adds whatever its assembly needs from the
other parts and takes the current wording from the rules. With --fresh it holds only what
its assembly needs. That clears declarations left from an earlier draft ("unknown domain"),
but a question that asks about another part directly then needs that name back in the
extract. Run tools/test.py --draft ID afterwards.

Several authors can share a title if each edits different parts. Then run every command
that reads the receipt under one lock, for example
flock tests/ID/ID.units python3 -B tools/reslice.py ID --sync --check PART
"""
from argparse import ArgumentParser
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from history import BOOK, ROOT, require
from test import LEXICON, digest, drafted, law

WORD = re.compile(r"[^\s(),:=<>+*@]+")


def blocks(text):
    """Each declaration, with the clauses under it, as (names, lines)."""
    found = []
    for line in text.splitlines(keepends=True):
        if line[:1].isspace() and line.strip():
            require(found, "A clause without a definition")
            found[-1][1].append(line)
        elif line.strip() and not line.startswith("#"):
            kind, _, rest = line.partition(" ")
            name = WORD.match(rest.lstrip("\\"))
            found.append(((kind, name[0] if name and kind != "הנחה" else None), [line]))
    return found


def used(lines):
    """Identifiers outside labels and comment lines."""
    rules = " ".join(line for line in " ".join(lines).splitlines() if not line.lstrip().startswith("#"))
    return set(WORD.findall(re.sub(r'"(?:[^"]|"")*"', " ", rules)))


def extract(rules, own, before):
    """The declarations an assembly needs beyond its own parts, in the order of the rules."""
    everything = blocks(rules)
    index = {}
    for (kind, name), lines in everything:
        if name:
            index.setdefault(name, []).append((kind, lines))
    mine = {name for (_, name), _ in blocks(own) if name}
    wanted = {name for (_, name), _ in blocks(before) if name and name in index} - mine
    queue = list(wanted) + [word for word in used([own]) if word in index and word not in mine]
    wanted = set()
    while queue:
        name = queue.pop()
        if name in wanted or name in mine:
            continue
        wanted.add(name)
        for _, lines in index[name]:
            queue += [word for word in used(lines) if word in index]
    known = wanted | mine
    out, held = [], {"".join(lines) for (_, name), lines in blocks(own) if not name}
    for (_, name), lines in everything:
        text = "".join(lines)
        if name in wanted or (not name and text not in held and (inside := used(lines) & index.keys())
                              and inside <= known and inside & wanted):
            out.append(text)
    return "".join(out)


def main():
    parser = ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("id")
    parser.add_argument("stem", nargs="?")
    parser.add_argument("--sync", action="store_true")
    parser.add_argument("--fresh", action="store_true", help="like --sync, but forget what the extracts held before")
    parser.add_argument("--check", nargs="+", default=[], metavar="PART")
    args = parser.parse_args()
    folder = ROOT / "tests" / args.id
    stem = args.stem or args.id
    receipt, units = folder / f"{stem}.slices.json", folder / f"{stem}.units"
    info = json.loads(receipt.read_text())
    split = json.loads((units / "split.json").read_text())
    require(split["parts"], "No parts")
    book = (receipt.parent / info["book"]).resolve()
    target = drafted(book) if book.is_relative_to(BOOK.resolve()) else book
    parts = [f"{part}.law" for part in split["parts"]]
    joined = b""
    for name in parts:
        data = (units / name).read_bytes()
        require(data.endswith(b"\n") or name == parts[-1], f"{name} does not end with a newline")
        joined += data
    target.write_bytes(joined)
    if args.sync or args.fresh:
        # An extract that others in the same assembly rely on is settled first, where it stands alone.
        done = set()
        for case in sorted(split["assemblies"].values(), key=lambda case: sum(name not in parts for name in case["books"])):
            for name in case["books"]:
                if name.endswith(("deps.law", "dependencies.law")) and name not in parts and name not in done:
                    own = "".join((units / book).read_text() for book in case["books"] if book != name)
                    (units / name).write_text(extract(joined.decode(), own, "" if args.fresh else (units / name).read_text()))
                    done.add(name)
    files = set(parts)
    for case in split["assemblies"].values():
        files.update([*case["books"], case["record"], case["contract"]])
    info |= {"rules": digest(target), "spec": digest(units / "split.json"),
             "files": {name: digest(units / name) for name in [*[n for n in info["files"] if n in files],
                                                               *sorted(files - info["files"].keys())]}}
    receipt.write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n")
    print(f"{args.id}: {len(parts)} parts, {len(joined.splitlines())} lines")
    failed = False
    for part in args.check:
        case = split["assemblies"][part]
        with TemporaryDirectory() as scratch:
            manifest = Path(scratch) / f"{part}.parts"
            manifest.write_text("".join(f"{kind} {units / name} lexicon {LEXICON}\n" for kind, name in
                                        [*(("book", book) for book in case["books"]), ("record", case["record"])]))
            try:
                law("verify", manifest, units / case["contract"])
                print(f"{part}: passed")
            except ValueError as error:
                failed = True
                print(f"{part}: {error}")
    sys.exit(failed)


if __name__ == "__main__":
    main()
