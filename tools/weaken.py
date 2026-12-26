#!/usr/bin/env python3
"""Which parts of a law's rules could be wrong without any test noticing?

    weaken.py LAW [K/N | --sample 100 --seed 42] [--again FILE]

LAW is a folder name in publications/. Take out one ground, one alternative or one condition at a
time and run the contracts that read the latest draft. Print each unnoticed part with its line number.
K/N tries every Nth part starting with K (from 0). --sample selects up to that many parts without
replacement (default seed 0). --again replays the unnoticed parts in earlier output on the same rules,
without sampling them again. JOBS sets how many run at a time. After checking the unchanged draft, run
a contract only if it asks, directly or through other definitions, about the changed one.
A law whose tests are divided (*.slices.json) is not supported.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import cache
import json
import os
from pathlib import Path
from random import Random
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import get_ident
from typing import NamedTuple

from history import BOOK, ROOT
from survey import references
from test import LAW, drafted, latest, redirect

TOKEN = re.compile(r'"[^"]*"|[()]|#.*|[^\s()#"]+')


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


class Part(NamedTuple):
    line: int
    owner: str
    start: int
    end: int
    whole: bool = False
    occurrence: int = 1

    def missing(self, source):
        return "the whole ground" if self.whole else " ".join(source[self.start:self.end].split())

    def label(self, source):
        suffix = f" [{self.occurrence}]" if self.occurrence > 1 else ""
        return f"{self.line}: {self.missing(source)}{suffix}"

    def remove(self, source):
        return source[:self.start] + ("" if self.whole else " ") + source[self.end:]


def parts(source):
    """Locate each deletion by its offsets in the unchanged source."""
    heads, owner, at = [], None, 0
    for line, text in enumerate(source.splitlines(keepends=True), 1):
        head = re.match(r"הגדרה\s+([^\s(]+)", text)
        if head:
            owner = head[1]
        elif text.startswith("  לפי "):
            heads.append((line, owner, at, at + len(text)))
        at += len(text)
    counts = Counter(owner for _, owner, _, _ in heads)
    for line, owner, at, end in heads:
        if counts[owner] > 1:
            yield Part(line, owner, at, end, whole=True)
        close = at + len(source[at:end].rstrip())
        depth, body = 0, None
        for m in TOKEN.finditer(source, at, close):
            if m.group().startswith("#"):
                close = m.start()
                break
            depth += (m.group() == "(") - (m.group() == ")")
            if body is None and depth == 0 and m.group() == "אם":
                body = m.end()
        if body:
            seen = Counter()
            for a, b in operands(source, body, close):
                text = " ".join(source[a:b].split())
                seen[text] += 1
                yield Part(line, owner, a, b, occurrence=seen[text])


def weaker(source):
    """Every variant of the rules with one part less: (line number, what is missing, rules)."""
    for part in parts(source):
        yield part.line, part.missing(source), part.remove(source)


def select(source, stride=None, sample=None, seed=0, again=None):
    candidates = list(parts(source))
    if again is not None:
        lines = again.read_text().splitlines()
        labels = {line for line in lines if re.match(r"^\d+: ", line)}
        summary = re.match(r"^\d+ parts taken out by turns, \d+ tests: \d+ noticed, (\d+) not,", lines[-1] if lines else "")
        if (not labels and not summary) or (summary and int(summary[1]) != len(labels)):
            sys.exit("Empty or incomplete --again report")
        selected = [p for p in candidates if p.label(source) in labels]
        if len(selected) != len(labels):
            sys.exit("Some parts in --again are missing. Use output from the same rules")
        return selected
    if stride:
        k, n = map(int, stride.split("/"))
        return candidates[k::n]
    if sample is not None and sample < len(candidates):
        indices = Random(seed).sample(range(len(candidates)), sample)
        return [candidates[i] for i in sorted(indices)]
    return candidates


def words(text):
    return set(re.findall(r'[^\s(),@]+', re.sub('"[^"]*"', "", text)))


def definitions(book):
    uses, name = {}, None
    for line in book.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        head = re.match(r"(?:הגדרה|define)\s+([^\s(]+)\s*\(", line)
        name = head[1] if head else name if line[0].isspace() else None
        if name:
            uses.setdefault(name, set()).update(words(line))
    return uses


def dependencies(contract, graphs):
    """Follow references in the rules without rebuilding the graph for every record."""
    found, new = set(), words(contract)
    while new:
        name = new.pop()
        if name not in found:
            for graph in graphs:
                if name in graph:
                    found.add(name)
                    new.update(graph[name] - found)
    return found


def reached(contract, books):
    """The definitions that a contract asks about, directly or through others."""
    return dependencies(contract, [definitions(book) for book in books])


def verify(book, contract):
    """Only a completed verification or counterexample is evidence about a contract."""
    try:
        run = subprocess.run([LAW, "verify", book, contract, "--json"], capture_output=True, timeout=600)
    except subprocess.TimeoutExpired:
        sys.exit(f"Timed out verifying {contract.name}")
    try:
        report = json.loads(run.stdout)
    except ValueError:
        report = {}
    if isinstance(report, dict) and report.get("format") == "law.verify/1":
        result = run.returncode, report.get("status")
        if result == (0, "verified"):
            return "unnoticed"
        if result == (2, "counterexample"):
            return "noticed"
        failure = report.get("failure")
        if result == (1, "error") and isinstance(failure, dict) and failure.get("reason") in ("invalid", "inconsistent"):
            return "refused"
    detail = report.get("diagnostic") if isinstance(report, dict) else None
    detail = detail or run.stderr.decode(errors="replace").strip()[-300:]
    sys.exit(f"Cannot verify {contract.name} (exit {run.returncode}): {detail or 'missing or unexpected result'}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("law")
    parser.add_argument("stride", nargs="?", metavar="K/N")
    parser.add_argument("--sample", type=int)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--again", type=Path)
    args = parser.parse_args(argv)
    if args.stride:
        m = re.fullmatch(r"(\d+)/(\d+)", args.stride)
        if not m or int(m[1]) >= int(m[2]):
            parser.error("K/N requires 0 <= K < N")
    if args.sample is not None and (args.sample < 1 or args.stride):
        parser.error("use --sample with a positive count and without K/N")

    laws = latest()
    if args.law not in laws:
        parser.error("no such law")
    latest_rules = (laws[args.law] / "rules.law").resolve()
    targets = {latest_rules, (BOOK / args.law / "rules.law").resolve()}
    source = latest_rules.read_text()
    selected = select(source, args.stride, args.sample, args.seed, args.again)

    @cache
    def graph(path):
        return definitions(source if path in targets else drafted(path, laws).read_text())

    asks = {}
    for path in sorted((ROOT / "tests").glob("*/*.parts")):
        contract = path.with_suffix(".contract")
        if path.parent.name == "shared" or not contract.exists():
            continue
        inputs = {file for file, _ in references(path)}
        if inputs & targets:
            asks[path] = dependencies(contract.read_text(), [graph(file) for file in inputs])
    if not asks:
        sys.exit("No tests with a contract read this law")

    @cache
    def prepared(path, draft):
        return redirect(path, draft.parent, lambda file: draft if file in targets else drafted(file, laws))

    hits = Counter()

    def verdict(part):
        # Each worker reuses its own manifests. Only its copy of the rules changes.
        draft = Path(folder) / str(get_ident()) / "rules.law"
        draft.parent.mkdir(exist_ok=True)
        draft.write_text(source if part is None else part.remove(source))
        result = "unnoticed"
        for path in sorted(asks, key=lambda path: -hits[path]):
            if part is not None and part.owner is not None and part.owner not in asks[path]:
                continue
            status = verify(prepared(path, draft), path.with_suffix(".contract"))
            if status == "noticed":
                hits[path] += 1
                return status
            if status == "refused":
                result = status
        return result

    jobs = int(os.environ.get("JOBS", 4))
    counts = Counter()
    with TemporaryDirectory() as folder, ThreadPoolExecutor(jobs) as pool:
        if pool.submit(verdict, None).result() != "unnoticed":
            sys.exit("The tests do not pass as they are. Run tools/test.py --draft first")
        for i in range(0, len(selected), jobs * 4):
            batch = selected[i:i + jobs * 4]
            for part, result in zip(batch, pool.map(verdict, batch)):
                counts[result] += 1
                if result == "unnoticed":
                    print(part.label(source), flush=True)
    print(f"{len(selected)} parts taken out by turns, {len(asks)} tests: {counts['noticed']} noticed, "
          f"{counts['unnoticed']} not, {counts['refused']} left rules that do not run")


if __name__ == "__main__":
    main()
