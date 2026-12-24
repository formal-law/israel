#!/usr/bin/env python3
"""Which parts of a law's rules could be wrong without any test noticing?

    weaken.py LAW [K/N] [--again FILE]

LAW is a folder name in publications/. Take out one ground, one alternative or one condition at a
time and run the tests that read this law. What no test notices is printed with its line number.
K/N tries only every Nth part, starting with K (from 0). --again tries only the parts printed in FILE, the output of
an earlier run on the same rules. JOBS sets how many run at a time. A test runs only if it asks, directly or through
other definitions, about the changed one.
A law whose tests are divided (*.slices.json) is not supported.
"""
from concurrent.futures import ThreadPoolExecutor
from functools import cache
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from history import BOOK, ROOT
from test import LAW, drafted, latest, redirect

TOKEN = re.compile(r'"[^"]*"|[()]|[^\s()"]+')


def operands(text, start, end):
    """The spans that can be taken out of an expression, with the connective beside each."""
    depth, tokens, groups, opened = 0, [], [], None
    for m in TOKEN.finditer(text, start, end):
        word = m.group()
        if word == "(":
            if depth == 0:
                opened = m.end()
            depth += 1
        elif word == ")":
            depth -= 1
            if depth == 0:
                groups.append((opened, m.start()))
        elif depth == 0 and word in ("או", "וגם"):
            tokens.append((word, m.start(), m.end()))
    joints = [t for t in tokens if t[0] == "או"] or tokens
    if not joints:
        for group in groups:
            yield from operands(text, *group)
        return
    edges = [start] + [t[2] for t in joints], [t[1] for t in joints] + [end]
    for i, (a, b) in enumerate(zip(*edges)):
        yield (a, joints[i][2]) if i < len(joints) else (joints[-1][1], b)
        yield from operands(text, a, b)


def weaker(source):
    """Every variant of the rules with one part less: (line number, what is missing, rules)."""
    heads = [m.start() for m in re.finditer(r"^  לפי ", source, re.M)]
    ends = [m.start() for m in re.finditer(r"^(?=\S|  לפי )", source, re.M)] + [len(source)]
    owner = lambda at: source.rfind("\nהגדרה ", 0, at)
    for at in heads:
        end = min(e for e in ends if e > at)
        close = at + len(source[at:end].rstrip())
        line, clause = source.count("\n", 0, at) + 1, source[at:end]
        if sum(owner(other) == owner(at) for other in heads) > 1:
            yield line, "the whole ground", source[:at] + source[end:]
        depth, body = 0, None
        for m in TOKEN.finditer(clause):
            depth += (m.group() == "(") - (m.group() == ")")
            if depth == 0 and m.group() == "אם":
                body = at + m.end()
                break
        if body:
            for a, b in operands(source, body, close):
                yield line, " ".join(source[a:b].split()), source[:a] + " " + source[b:]


def reached(contract, books):
    """The definitions that a contract asks about, directly or through others."""
    words = lambda text: set(re.findall(r'[^\s(),@]+', re.sub('"[^"]*"', "", text)))
    uses, name = {}, None
    for line in "\n".join(books).splitlines():
        head = re.match(r"(?:הגדרה|define) ([^\s(]+)\(", line)
        name = head[1] if head else name if line.startswith(" ") else None
        if name:
            uses.setdefault(name, set()).update(words(line))
    found, new = set(), words(contract) & uses.keys()
    while new:
        found |= new
        new = set().union(*(uses[name] for name in new)) & uses.keys() - found
    return found


def main():
    name, *rest = sys.argv[1:]
    again = Path(rest[rest.index("--again") + 1]).read_text().splitlines() if "--again" in rest else None
    k, n = map(int, rest[0].split("/")) if rest and rest[0] != "--again" else (0, 1)
    laws = latest()
    source = (laws[name] / "rules.law").read_text()
    published = (BOOK / name / "rules.law").resolve()
    tests = ROOT / "tests"
    manifests = []
    for path in sorted(tests.glob("*/*.parts")):
        reads = {(path.parent / word).resolve() for word in path.read_text().split() if word.endswith("rules.law")}
        if published in reads and path.with_suffix(".contract").exists():
            manifests.append(path)
    if not manifests:
        sys.exit("No tests with a contract read this law")

    @cache
    def asks(path):
        """The definitions on which this test depends."""
        books = []
        with TemporaryDirectory() as folder:
            redirect(path, folder, lambda file: books.append(drafted(file, laws).read_text()) or file)
        return reached(path.with_suffix(".contract").read_text(), books)

    hits = dict.fromkeys(manifests, 0)

    def verdict(rules, changed=None):
        tests = [path for path in sorted(manifests, key=lambda path: -hits[path]) if changed is None or changed in asks(path)]
        with TemporaryDirectory() as folder:
            draft = Path(folder) / "rules.law"
            draft.write_text(rules)
            broken = bool(tests)
            for path in tests:
                book = redirect(path, folder, lambda file: draft if file == published else drafted(file, laws))
                run = subprocess.run([LAW, "verify", book, path.with_suffix(".contract")], capture_output=True, encoding="utf-8")
                if run.returncode and "failed at" in run.stdout + run.stderr:
                    hits[path] += 1
                    return "noticed"
                broken = broken and run.returncode != 0
            return "refused" if broken else "unnoticed"

    if verdict(source) != "unnoticed":
        sys.exit("The tests do not pass as they are. Run tools/test.py --draft first")
    variants = [v for v in weaker(source) if again is None or f"{v[0]}: {v[1]}" in again][k::n]
    lines, verdicts = source.splitlines(), []
    owner = lambda at: next(re.match(r"הגדרה ([^\s(]+)", line)[1] for line in reversed(lines[:at]) if line.startswith("הגדרה "))
    with ThreadPoolExecutor(int(os.environ.get("JOBS", 4))) as pool:
        for (line, part, _), result in zip(variants, pool.map(lambda v: verdict(v[2], owner(v[0])), variants)):
            verdicts.append(result)
            if result == "unnoticed":
                print(f"{line}: {part}", flush=True)
    print(f"{len(variants)} parts taken out by turns, {len(manifests)} tests: {verdicts.count('noticed')} noticed, "
          f"{verdicts.count('unnoticed')} not, {verdicts.count('refused')} left rules that do not run")


if __name__ == "__main__":
    main()
