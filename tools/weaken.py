#!/usr/bin/env python3
"""Which parts of a law's rules could be wrong without any test noticing?

    weaken.py LAW [K/N]

LAW is a folder name in publications/. Take out one ground, one alternative or one condition at a
time and run the tests that read this law. What no test notices is printed with its line number.
K/N tries only every Nth part, starting with K (from 0). JOBS sets how many run at a time.
A law whose tests are divided (*.slices.json) is not supported.
"""
from concurrent.futures import ThreadPoolExecutor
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


def main():
    name = sys.argv[1]
    k, n = map(int, sys.argv[2].split("/")) if len(sys.argv) > 2 else (0, 1)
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

    def verdict(rules):
        with TemporaryDirectory() as folder:
            changed = Path(folder) / "rules.law"
            changed.write_text(rules)
            broken = True
            for path in manifests:
                book = redirect(path, folder, lambda file: changed if file == published else drafted(file, laws))
                run = subprocess.run([LAW, "verify", book, path.with_suffix(".contract")], capture_output=True, encoding="utf-8")
                if run.returncode and "failed at" in run.stdout + run.stderr:
                    return "noticed"
                broken = broken and run.returncode != 0
            return "refused" if broken else "unnoticed"

    if verdict(source) != "unnoticed":
        sys.exit("The tests do not pass as they are. Run tools/test.py --draft first")
    variants = list(weaker(source))[k::n]
    with ThreadPoolExecutor(int(os.environ.get("JOBS", 4))) as pool:
        verdicts = list(pool.map(lambda v: verdict(v[2]), variants))
    for (line, part, _), result in zip(variants, verdicts):
        if result == "unnoticed":
            print(f"{line}: {part}")
    print(f"{len(variants)} parts taken out by turns, {len(manifests)} tests: {verdicts.count('noticed')} noticed, "
          f"{verdicts.count('unnoticed')} not, {verdicts.count('refused')} left rules that do not run")


if __name__ == "__main__":
    main()
