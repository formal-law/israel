#!/usr/bin/env python3
"""Trace repeated argument sorts in the latest rules in publications/.

    python3 -B tools/audit_roles.py                         # person carrier
    python3 -B tools/audit_roles.py keepers assignment       # line worklist
    python3 -B tools/audit_roles.py --all-sorts --json       # all groups and calls

One group per declaration and repeated carrier. Preserve nominal role sorts
in the output, including for pairs with different roles on one carrier.
A call to a declaration with
two selected groups counts once in each. Positions and lines start at 1.
An unnamed input field and a one-letter binding can occur in the same group.
Keep named groups too. Check who does what to whom in each call and try
swapping the two actors in a test with the other facts fixed.

JSON lists each call's arguments at the group's positions. A numeric origin
is a position in the caller's head. Local roles include clause witnesses and
quantified variables. Reversed means two head positions appear in descending
order. This can be intentional. The scan sees only calls within this file,
does no linking and cannot judge the meaning or direction of a role.

Omissions report a position absent from at least one route in a clause
body. A separate list shows positions present on every route but mentioned
only under a negation on some route. A missing agreement, for instance,
cannot by itself establish that a person is an eligible owner. Follow
conjunctions, alternatives and positive existentials. Treat other tests
as units. Check the coverage, caller and actual evidence separately.

For other person groups, look for two positions in a clause that share
no chain of tests, or only share one through dates in the head. Try two
qualified officials on the same day. General powers often apply to both.
An actual request, order or response can belong to just one of them.
"""
import argparse
from collections import defaultdict
from itertools import combinations
import json
from subprocess import TimeoutExpired
import sys

from case_slices import titles
from history import ROOT, require
from test import LEXICON, latest, law

PERSON = "אדם"
DATE = "תאריך"


def locate(source, doc):
    """Hereby preserves declaration and clause order, but omits original line numbers."""
    require(doc["format"] == "hereby.structure/1", "Unexpected structure format")
    lines = defaultdict(list)
    for i, raw in enumerate(source.splitlines(), 1):
        if words := raw.split(maxsplit=1):
            lines[words[0]].append(i)
    for keyword, items in [("נתון", doc["inputs"]), ("הגדרה", doc["relations"]),
                           ("לפי", [c for r in doc["relations"] for c in r["clauses"]])]:
        for line, item in zip(lines[keyword], items, strict=True):
            item["line"] = line
    return list(zip(lines["הנחה"], doc["assumptions"], strict=True))


def calls(tree, local):
    """Walk formulae, quantities and lists of cells including matching pairs."""
    if not isinstance(tree, list) or not tree:
        return
    tag = tree[0]
    if tag == "call":
        yield tree[1], tree[2], local
    elif tag in ("every", "some", "count"):
        yield from calls(tree[3], local | {tree[1]})
    elif tag == "sum":
        yield from calls(tree[3], local | {name for name, _ in [*tree[1], tree[2]]})
    else:
        for part in tree:
            yield from calls(part, local)


def one_letter(name):
    return len(name) == 1 and name.isalpha()


def mentioned(tree, *, routes=True, skip_negated=False):
    """Names on every route, optionally ignoring negated tests as a whole."""
    if not isinstance(tree, list) or not tree:
        return set()
    tag = tree[0]
    if tag == "role":
        return {tree[1]}
    if routes and tag == "not" and skip_negated:
        return set()
    if routes and tag in ("and", "or"):
        left = mentioned(tree[1], skip_negated=skip_negated)
        right = mentioned(tree[2], skip_negated=skip_negated)
        return left | right if tag == "and" else left & right
    if routes and tag == "some":
        return mentioned(tree[3], skip_negated=skip_negated)
    return set().union(*(mentioned(child, routes=False) for child in tree))


def tests(tree):
    """Variables in each test. Combine alternatives and retain negative tests."""
    if not isinstance(tree, list) or not tree:
        return
    tag = tree[0]
    if tag in ("and", "or"):
        yield from tests(tree[1])
        yield from tests(tree[2])
    elif tag in ("some", "every"):
        yield from tests(tree[3])
    elif tag == "not":
        yield from tests(tree[1])
    else:
        yield mentioned(tree, routes=False)


def connected(edges, start, skip):
    reached = {start}
    while True:
        size = len(reached)
        for edge in edges:
            if edge & reached:
                reached.update(edge - skip)
        if len(reached) == size:
            return reached


def separate_people(relation, fields):
    """Screen whole clauses conservatively. A shared spelling can mask a gap."""
    dates = {name for name, sort in relation["roles"] if sort == DATE}
    coverage = list(tests(relation["coverage"]))
    for clause in relation["clauses"]:
        edges = coverage + list(tests(clause["body"]))
        for i, j in combinations(fields, 2):
            if fields[j] not in connected(edges, fields[i], dates):
                via_date = fields[j] in connected(edges, fields[i], set())
                yield dict(line=clause["line"], positions=[i, j], via_date=via_date)


def groups(source, doc, sort=PERSON):
    assumptions = locate(source, doc)
    carriers = {name: spec[1] for name, spec in doc["types"]["sorts"] if spec[0] == "role"}
    by_name = defaultdict(list)
    for kind, declarations in [("input", doc["inputs"]), ("derived", doc["relations"])]:
        for item in declarations:
            positions = defaultdict(list)
            for i, (_, t) in enumerate(item["roles"], 1):
                positions[carriers.get(t, t)].append(i)
            for t, indices in positions.items():
                if len(indices) < 2 or (sort is not None and t != sort):
                    continue
                fields = {i: item["roles"][i - 1][0] for i in indices}
                omissions = []
                negated_only = []
                for clause in item.get("clauses", []):
                    needed = mentioned(clause["body"])
                    absent = [i for i, role in fields.items() if role not in needed]
                    if absent:
                        omissions.append(dict(line=clause["line"], positions=absent))
                    indirect = needed - mentioned(clause["body"], skip_negated=True)
                    positions_in_negation = [i for i, role in fields.items() if role in indirect]
                    if positions_in_negation:
                        negated_only.append(dict(line=clause["line"], positions=positions_in_negation))
                separate = []
                if kind == "derived" and t == PERSON and not (omissions or negated_only):
                    separate = list(separate_people(item, fields))
                by_name[item["name"]].append(dict(
                    kind=kind, name=item["name"], line=item["line"], sort=t, positions=indices,
                    sorts=[item["roles"][i - 1][1] for i in indices],
                    omissions=omissions, negated_only=negated_only, separate_people=separate,
                    roles=list(fields.values()), unnamed=[i for i, r in fields.items() if not r],
                    one_letter=[i for i, r in fields.items() if one_letter(r)], calls=[]))
    if not by_name:
        return []

    def record(tree, line, caller=None, witnesses=()):
        head = {r: i for i, (r, _) in enumerate(caller["roles"], 1)} if caller else {}
        for name, terms, local in calls(tree, {r for r, _ in witnesses}):
            for group in by_name.get(name, ()):
                require(len(terms) >= max(group["positions"]), f"Line {line} lacks an argument")
                args = [terms[i - 1] for i in group["positions"]]
                origins = ["value" if tag == "value" else
                           "local" if x in local else head.get(x, "unbound") for tag, x in args]
                direct = [p for p in origins if isinstance(p, int)]
                group["calls"].append(dict(
                    line=line, caller=caller["name"] if caller else None,
                    arguments=[x for _, x in args], origins=origins,
                    one_letter=[i for i, (tag, x) in zip(group["positions"], args)
                                if tag == "role" and one_letter(x)],
                    reversed=direct != sorted(direct)))

    for line, tree in assumptions:
        record(tree, line)
    for relation in doc["relations"]:
        record(relation["coverage"], relation["line"], relation)
        for clause in relation["clauses"]:
            record(clause["body"], clause["line"], relation, clause["witnesses"])
    rows = [row for items in by_name.values() for row in items]
    for row in rows:
        row["calls"].sort(key=lambda call: call["line"])
    return sorted(rows, key=lambda row: row["line"])


def scan(ids, sort):
    names, laws = titles(), latest()
    require(laws.keys() <= names.keys(), "Missing reader ID")
    files = {names[k]: folder / "rules.law" for k, folder in laws.items()}
    require(len(files) == len(laws), "Duplicate reader ID")
    wanted = set(ids) or files.keys()
    unknown = wanted - files.keys()
    require(not unknown, f"Unknown reader IDs {ascii(sorted(unknown))}")
    for key in sorted(wanted):
        path = files[key]
        relative = str(path.relative_to(ROOT))
        try:
            doc = json.loads(law("--lexicon", LEXICON, "structure", path))
            rows = groups(path.read_text(), doc, sort)
        except TimeoutExpired as error:
            raise ValueError(f"{key}: law structure timed out") from error
        except OSError as error:
            raise ValueError(f"{key}: {error.strerror}") from error
        except ValueError as error:
            detail = str(error).replace(str(path), relative).replace(str(LEXICON), LEXICON.name)
            raise ValueError(f"{key}: {ascii(detail)}") from error
        yield dict(id=key, path=relative, groups=rows)


def totals(books):
    rows = [r for b in books for r in b["groups"]]
    uses = [c for r in rows for c in r["calls"]]
    result = dict(scanned=len(books), matched=sum(bool(b["groups"]) for b in books),
                  groups=len(rows), calls=len(uses), local=sum("local" in c["origins"] for c in uses),
                  reversed=sum(c["reversed"] for c in uses),
                  omissions=sum(bool(r["omissions"]) for r in rows),
                  negated_only=sum(bool(r["negated_only"]) for r in rows),
                  separate_people=sum(bool(r["separate_people"]) for r in rows),
                  one_letter_calls=sum(bool(c["one_letter"]) for c in uses))
    for kind in ("input", "derived"):
        selected = [r for r in rows if r["kind"] == kind]
        result[kind] = dict(groups=len(selected),
                            unnamed=sum(bool(r["unnamed"]) for r in selected),
                            one_letter=sum(bool(r["one_letter"]) for r in selected))
    return result


def worklist(book):
    def numbers(items):
        return ",".join(map(str, sorted(set(items)))) or "-"

    for row in book["groups"]:
        uses = row["calls"]
        print(book["id"], row["kind"], row["line"], "positions", numbers(row["positions"]),
              "unnamed", numbers(row["unnamed"]), "one-letter", numbers(row["one_letter"]),
              "calls", numbers(c["line"] for c in uses),
              "local", numbers(c["line"] for c in uses if "local" in c["origins"]),
              "reversed", numbers(c["line"] for c in uses if c["reversed"]),
              "one-letter calls", numbers(c["line"] for c in uses if c["one_letter"]))
        for omission in row["omissions"]:
            print("  clause", omission["line"], "a route omits positions", numbers(omission["positions"]))
        for finding in row["negated_only"]:
            print("  clause", finding["line"], "a route mentions only under negation, positions",
                  numbers(finding["positions"]))
        for pair in row["separate_people"]:
            link = "linked only through head dates" if pair["via_date"] else "no shared chain of tests"
            print("  clause", pair["line"], "person positions", numbers(pair["positions"]), link)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ids", nargs="*", metavar="ID", help="reader IDs, default all latest drafts")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--sort", default=PERSON, help="carrier name, default person")
    mode.add_argument("--all-sorts", action="store_true", help="include every repeated sort")
    parser.add_argument("--json", action="store_true", help="include paths, names and every call")
    args = parser.parse_intermixed_args(argv)
    sort = None if args.all_sorts else args.sort
    try:
        books = list(scan(args.ids, sort))
    except ValueError as error:
        parser.error(str(error))
    counts = totals(books)
    if args.json:
        json.dump(dict(sort=sort, totals=counts, books=books), sys.stdout)
        print()
        return
    print("{matched} of {scanned} titles with repeated arguments. "
          "{groups} declaration/sort groups.".format(**counts))
    for kind in ("input", "derived"):
        print(kind, "{groups} groups, {unnamed} with unnamed fields, "
              "{one_letter} with one-letter names.".format(**counts[kind]))
    print("{calls} calls to groups, {one_letter_calls} with one-letter arguments, "
          "{local} with local roles, {reversed} reversing head positions.".format(**counts))
    print("{omissions} groups have a clause route omitting at least one position.".format(**counts))
    print("{negated_only} groups have a route using a position only under negation.".format(**counts))
    if sort in (PERSON, None):
        print("{separate_people} other groups have a person pair with no link beyond possible head dates.".format(**counts))
    if args.ids:
        for book in books:
            worklist(book)
    else:
        print("Pass reader IDs for line numbers or --json for all details.")


if __name__ == "__main__":
    main()
